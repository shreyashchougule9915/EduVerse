import asyncio
import traceback
from fastapi import Request
from backend.main import root

async def dummy_receive():
    return {}

async def dummy_send(message):
    pass

async def test():
    try:
        scope = {'type': 'http', 'method': 'GET', 'path': '/', 'headers': []}
        req = Request(scope)
        response = await root(req)
        await response(scope, dummy_receive, dummy_send)
    except Exception as e:
        traceback.print_exc()

asyncio.run(test())
