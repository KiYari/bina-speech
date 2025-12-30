from fastapi import FastAPI, Request
from fastapi.responses import Response
import tts
import json
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В продакшене укажите конкретные домены
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


@app.post("/say")
async def say_text(request: Request):
    try:
        # Получаем текст из тела запроса
        body = await request.json()
        text = body.get("text", "")

        if not text:
            return {"error": "No text provided"}

        # Генерируем аудио
        audio_data, sample_rate = await tts.generate_audio(text)

        # Конвертируем в WAV
        wav_bytes = tts.create_wav_bytes(audio_data, sample_rate)

        # Возвращаем аудиофайл
        return Response(
            content=wav_bytes,
            media_type="audio/wav",
            headers={
                "Content-Disposition": "attachment; filename=audio.wav",
                "Access-Control-Allow-Origin": "*"  # Для CORS
            }
        )
    except Exception as e:
        return {"error": str(e)}