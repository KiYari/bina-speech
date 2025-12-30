from silero import silero_tts
import io
import numpy as np


async def generate_audio(text: str):
    model, example_text = silero_tts(language='ru', speaker='v5_1_ru')
    audio = model.apply_tts(text=text)
    return audio.numpy(), 58000


def create_wav_bytes(audio_data, sample_rate):
    """Convert numpy array to WAV bytes"""
    import wave
    import struct

    # Convert to int16
    audio_int16 = (audio_data * 32767).astype(np.int16)

    # Create WAV file in memory
    wav_io = io.BytesIO()

    with wave.open(wav_io, 'wb') as wav_file:
        wav_file.setnchannels(1)  # mono
        wav_file.setsampwidth(2)  # 2 bytes (16 bits)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(audio_int16.tobytes())

    wav_io.seek(0)
    return wav_io.getvalue()