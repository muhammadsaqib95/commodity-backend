from fastapi import FastAPI, WebSocket
import asyncio
import random
import time

app = FastAPI()

@app.get("/")
def health():
    return {"status": "ok"}

@app.websocket("/ws/prices")
async def price_stream(ws: WebSocket):
    await ws.accept()
    price = 2000.0  # starting gold price

    try:
        while True:
            price += random.uniform(-1, 1)
            payload = {
                "symbol": "GOLD",
                "price": round(price, 2),
                "timestamp": int(time.time())
            }
            await ws.send_json(payload)
            await asyncio.sleep(1)
    except Exception:
        print("Client disconnected")
