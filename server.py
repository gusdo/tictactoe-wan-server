import asyncio
import websockets
import os

clientes = []

async def manejar_cliente(websocket, path):
    global clientes

    if len(clientes) >= 2:
        await websocket.send("FULL")
        await websocket.close()
        return

    clientes.append(websocket)
    id_cliente = len(clientes) - 1
    print(f"Jugador {id_cliente} conectado. Total: {len(clientes)}")

    try:
        async for mensaje in websocket:
            otro = 1 - id_cliente
            if 0 <= otro < len(clientes):
                try:
                    await clientes[otro].send(mensaje)
                except:
                    pass
    except Exception as e:
        print("Error en manejo cliente:", e)
    finally:
        print("Cliente desconectado")
        if websocket in clientes:
            clientes.remove(websocket)

async def main():
    PORT = int(os.environ.get("PORT", 10000))
    print("Servidor WebSocket escuchando en puerto", PORT)
    async with websockets.serve(manejar_cliente, "0.0.0.0", PORT):
        await asyncio.Future()  # mantener vivo

if __name__ == "__main__":
    asyncio.run(main())
