async def play_audio(websocket, text: str):

    fake_audio_bytes = text.encode("utf-8")

    await websocket.send_bytes(fake_audio_bytes)
