"""Voz por defecto de los reels desde el 2-dic-2026: Kokoro (Apache 2.0, uso comercial), elegida por Hugo: em_santa.
Otras voces en español: ef_dora (mujer), em_alex (hombre). Si Kokoro falla, cae a Piper davefx.
Uso en Python:  from tts import hablar;  a = hablar("texto", voz="em_santa", velocidad=0.95)  # float32 a 22050 Hz, escala int16, sin silencios
Uso en shell:   python3 generador/tts.py "texto" salida.wav [voz] [velocidad]"""
import os, subprocess, sys, wave
import numpy as np
SR = 22050
BASE = os.path.expanduser("~/voces/kokoro/")
URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
VOZ_DEFECTO = "em_santa"
_K = None

def asegurar():
    try:
        import kokoro_onnx  # noqa
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "kokoro-onnx", "soundfile"], check=True)
    os.makedirs(BASE, exist_ok=True)
    for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
        if not os.path.exists(BASE + f) or os.path.getsize(BASE + f) < 1e6:
            subprocess.run(["curl", "-sL", "--retry", "3", "-o", BASE + f, URL + f], check=True)

def _recortar(a):
    nz = np.where(np.abs(a) > 300)[0]
    return a[max(0, nz[0] - 300): nz[-1] + 700] if len(nz) else a

def _piper(texto, ls=1.05):
    m = os.path.expanduser("~/voces/es_ES-davefx-medium.onnx"); p = "/tmp/_tts_piper.wav"
    subprocess.run([sys.executable, "-m", "piper", "-m", m, "--length-scale", str(ls), "-f", p], input=texto.encode(), check=True, capture_output=True)
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)

def hablar(texto, voz=VOZ_DEFECTO, velocidad=0.95):
    global _K
    texto = texto.replace("RECEPCIÓN", "recepción").replace("IA", "ia") if voz else texto
    try:
        if _K is None:
            asegurar()
            from kokoro_onnx import Kokoro
            _K = Kokoro(BASE + "kokoro-v1.0.onnx", BASE + "voices-v1.0.bin")
        a, sr = _K.create(texto, voice=voz, speed=velocidad, lang="es")
        a = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a).astype(np.float32) * 32767
    except Exception as e:
        print("Kokoro falló, uso Piper:", e, file=sys.stderr)
        a = _piper(texto, 1.0 / max(0.5, velocidad))
    return _recortar(a)

def guardar(a, path):
    with wave.open(path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.clip(-32768, 32767).astype(np.int16).tobytes())

if __name__ == "__main__":
    v = sys.argv[3] if len(sys.argv) > 3 else VOZ_DEFECTO
    s = float(sys.argv[4]) if len(sys.argv) > 4 else 0.95
    guardar(hablar(sys.argv[1], v, s), sys.argv[2])
