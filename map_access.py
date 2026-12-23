"""Optional, loopback-only map snapshot service. Expose only the single POST via HTTPS."""
import asyncio
import hashlib
import re
import time
from pathlib import Path
from aiohttp import web

class MapAccess:
    def __init__(self, root, world, platforms, store, now=time.monotonic):
        self.root = Path(root).resolve(strict=True)
        self.world = int(world)
        self.platforms = frozenset(platforms)
        self.store = store
        self.now = now
        self.tickets = {}
        self.limits = {}
        self.jobs = asyncio.Semaphore(2)
        self.runner = None

    async def authorize(self, event, code):
        if not event.is_private_chat() and not event.get_group_id():
            return "请用原绑定账号私聊机器人或在群聊中发送。"
        platform = str(event.get_platform_id() or "").strip()
        user = str(event.get_sender_id() or "").strip()
        if not user or platform not in self.platforms or user == "unknown":
            return "该平台不可用。"
        if not re.fullmatch("[0-9a-fA-F]{12}",code):
            return "请核对游戏内显示的 12 位请求码。"
        owner = f"{platform}:{user}"
        records = await self.store.get_by_owner(owner)
        players = [r.player_name for r in records if r.owner_key == owner]
        now = self.now()
        self.tickets = {k:v for k,v in self.tickets.items() if v[0]>now}
        self.limits = {k:v for k,v in self.limits.items() if v>now}
        code = code.lower()
        if not players:
            return "请使用已经绑定的账号。"
        if len(self.tickets)>=512 or owner in self.limits or code in self.tickets:
            return "请求过于频繁或已确认，请稍后再试。"
        self.limits[owner] = now + 15
        self.tickets[code] = (now+120, owner, frozenset(players))
        return "已确认地图预载。请在 2 分钟内回到原设备点击下载。"

    def snapshot(self):
        # A private, pre-exported directory. Never accept a filename from a request.
        data=bytearray(f"MQ1 {self.world}\n".encode())
        for x,z in [(-1,-1),(-1,0),(0,-1),(0,0)]:
            p=self.root/f"{x}_{z}.zip"
            if p.resolve()!=p or not p.is_file() or p.stat().st_size>2097152:
                raise ValueError("Map unavailable")
            with p.open('rb') as f:
                part=f.read(2097153)
            if not 0<len(part)<=2097152: raise ValueError("Invalid size")
            data.extend(f"{x} {z} {len(part)} {hashlib.sha256(part).hexdigest()}\n".encode())
            data.extend(part)
        return bytes(data)

    async def redeem(self, request):
        # No name, code or session key in a URL. A failed attempt cannot enumerate bindings.
        deny=web.Response(status=403,headers={"Cache-Control":"no-store"})
        if request.headers.get("Content-Encoding") or request.content_type!="application/octet-stream" or request.headers.get("Origin"):
            return deny
        body=await request.read()
        if not re.fullmatch(rb"[A-Za-z0-9_]{1,16} [0-9a-f]{64}",body):return deny
        player,_=body.decode("ascii").split(" ")
        code=hashlib.sha256(body).hexdigest()[:12]
        ticket=self.tickets.pop(code,None)
        if ticket is None or ticket[0]<=self.now() or player not in ticket[2]:return deny
        async with self.jobs:
            record=await self.store.get_by_player(player)
            if (not record or record.owner_key!=ticket[1] or record.player_name!=player
                or self.now()>=ticket[0]):return deny
            try: data=await asyncio.to_thread(self.snapshot)
            except (ValueError,OSError):return web.Response(status=503)
            return web.Response(body=data,content_type="application/octet-stream",
                headers={"Cache-Control":"private, no-store","X-Content-Type-Options":"nosniff"})

    async def start(self,port):
        app=web.Application(client_max_size=128)
        app.router.add_post('/map-seed/v1',self.redeem)
        self.runner=web.AppRunner(app,access_log=None)
        await self.runner.setup()
        await web.TCPSite(self.runner,"127.0.0.1",port).start()
    async def close(self):
        self.tickets.clear()
        if self.runner: await self.runner.cleanup()
