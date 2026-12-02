"""Voz por defecto de los reels desde el 2-dic-2026: Kokoro (Apache 2.0, uso comercial), elegida por Hugo: em_santa.
Otras voces en español: ef_dora (mujer), em_alex (hombre). Si Kokoro falla, cae a Piper davefx.
Uso en Python:  from tts import hablar;  a = hablar("texto", voz="em_santa", velocidad=0.95)  # float32 a 22050 Hz, escala int16, sin silencios
Uso en shell:   python3 generador/tts.py "texto" salida.wav [voz] [velocidad]"""
import os, re, subprocess, sys, wave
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

# Pronunciación (2-dic): Kokoro/espeak dice "con ya" para IA, "wats app" para WhatsApp y "roBER" para Rober.
PRONUNCIACION = {r"\bIA\b": "i a", r"\bWhatsApps?\b": "guasap", r"\bwhatsapps?\b": "guasap", r"RECEPCIÓN": "recepción",
                 r"norte\.local": "norte punto local", r"\bE1\b": "e uno", r"\bRober\b": "Róber", r"\bMD\b": "eme de",
                 r"\b24/7\b": "veinticuatro horas, siete días", r"(\d+) ?€": r"\1 euros"}

def pronunciar(texto, extra=None):
    """Texto tal y como debe leerlo la voz (diccionario general + el de la historia)."""
    for a, b in {**PRONUNCIACION, **{rf"\b{re.escape(k)}\b": v for k, v in (extra or {}).items()}}.items():
        texto = re.sub(a, b, texto)
    return texto

_VOC = "aeiouáéíóúü"
def _silabas_vocalicas(w):
    """Grupos vocálicos aproximados (diptongos con i/u átonas juntos)."""
    g = re.findall(r"[aeiouáéíóúü]+", w.lower())
    out = []
    for x in g:  # hiato entre dos fuertes (a, e, o) o con tilde en i/u = dos núcleos
        partes = re.findall(r"[iuü]*[aeoáéóíú][iuü]*|[iuü]+", x)
        out += partes if partes else [x]
    return out

def silaba_tonica(w):
    """Índice (desde el final, 1 = última) de la sílaba que debe llevar el acento según la ortografía."""
    nucleos = _silabas_vocalicas(w)
    if len(nucleos) < 2: return None
    for k, n in enumerate(nucleos):
        if re.search("[áéíóú]", n): return len(nucleos) - k
    return 2 if re.search(r"[aeiouns]$", w.lower()) else 1

def revisar_acentos(texto):
    """Compara dónde pone el acento la voz (fonética de Kokoro/espeak) con la regla ortográfica. Devuelve avisos."""
    asegurar()
    from kokoro_onnx import Kokoro
    global _K
    if _K is None: _K = Kokoro(BASE + "kokoro-v1.0.onnx", BASE + "voices-v1.0.bin")
    avisos = []
    for w in re.findall(r"[A-Za-zÁÉÍÓÚáéíóúÑñü]+", texto):
        esperado = silaba_tonica(w)
        if not esperado: continue
        ph = _K.tokenizer.phonemize(w.lower(), "es")
        nuc = re.findall(r"ˈ?[aeiouɛɔ]+", ph.replace("ˌ", ""))
        tonica = [k for k, n in enumerate(nuc) if n.startswith("ˈ")]
        if not tonica or len(nuc) < 2: continue
        real = len(nuc) - tonica[-1]
        if real != esperado: avisos.append(f"{w}: la voz acentúa la sílaba {real} desde el final y debería ser la {esperado} ({ph})")
    return avisos

def hablar(texto, voz=VOZ_DEFECTO, velocidad=0.95, extra=None):
    global _K
    texto = pronunciar(texto, extra)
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
