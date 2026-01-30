from starlette.applications import Starlette
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles
from starlette.responses import JSONResponse
from starlette.requests import Request

import uvicorn

class Server():
    def __init__(self, keypress):
        self.keypress = keypress

        routes = [
            Route("/", methods=["POST"], endpoint=self.__api__),
            Mount('/', app=StaticFiles(directory='static', html=True), name="static"),
        ]

        self.app = Starlette(routes=routes)
    
    async def __api__(self, request):
        body = await request.json()
        self.keypress(body['ev'])
        return JSONResponse({ 'ok': True })

    
    def run(self):
        uvicorn.run('main:server.app', host='0.0.0.0')


# async def api(request):
#     body = await request.json()
#     if body['ev'] not in [-2, -1, 0, 1, 2]: return JSONResponse({ 'ok': False })
#     events = [InputEvent(a, b) for a, b in zip([evs[body['ev']], evs[body['ev']], evs[3]], [1, 0, 0])]
#     uinput.send_events(events)
#     return JSONResponse({ 'ok': True })

