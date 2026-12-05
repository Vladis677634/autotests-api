import asyncio
import websockets
from websockets import ServerConnection

async def echo(websocket: ServerConnection):
    async for message in websocket:
        print(f"Получено сообщение: {message}")
        response = f"Сервер получил: {message}"(.venv) PS C:\Users\nusra\PycharmProjects\autotests-api> pip install websockets
