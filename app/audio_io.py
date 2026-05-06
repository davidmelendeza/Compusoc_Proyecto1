import tempfile
from pathlib import Path

import numpy as np
import sounddevice as sd
import soundfile as sf

from app.config import settings


def list_input_devices():
    devices = sd.query_devices()
    results = []
    for idx, device in enumerate(devices):
        if device.get("max_input_channels", 0) > 0:
            results.append({
                "index": idx,
                "name": device["name"],
                "max_input_channels": device["max_input_channels"],
                "default_samplerate": device["default_samplerate"],
            })
    return results


def print_input_devices():
    devices = list_input_devices()
    if not devices:
        print("No se encontraron dispositivos de entrada.")
        return

    print("\nDispositivos de entrada disponibles:\n")
    for d in devices:
        print(
            f"[{d['index']}] {d['name']} | "
            f"canales={d['max_input_channels']} | "
            f"default_sr={d['default_samplerate']}"
        )
    print("")


def _resolve_input_device():
    if settings.input_device_index.strip() == "":
        return None
    return int(settings.input_device_index)


def record_chunk_to_tempfile():
    sample_rate = settings.sample_rate
    channels = settings.channels
    duration = settings.chunk_seconds
    input_device = _resolve_input_device()

    num_frames = int(duration * sample_rate)

    print(f"\nGrabando {duration} segundos desde el micrófono...")
    audio = sd.rec(
        num_frames,
        samplerate=sample_rate,
        channels=channels,
        dtype="float32",
        device=input_device
    )
    sd.wait()
    print("Grabación terminada.")

    if channels == 1:
        mono_audio = audio.reshape(-1)
    else:
        mono_audio = np.mean(audio, axis=1)

    rms = float(np.sqrt(np.mean(np.square(mono_audio)))) if len(mono_audio) else 0.0

    temp_dir = Path("data/temp")
    temp_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False,
        dir=str(temp_dir)
    ) as tmp:
        temp_path = tmp.name

    sf.write(temp_path, mono_audio, sample_rate)
    return temp_path, rms