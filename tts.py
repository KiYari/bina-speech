from silero import silero_tts
import sounddevice as sd


async def say(text: str):
    model, example_text = silero_tts(language='ru',
                                     speaker='v5_1_ru')
    audio = model.apply_tts(text=text)

    sd.play(audio.numpy(), samplerate=58000)
    sd.wait()

    return audio