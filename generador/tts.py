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

# ---------------------------------------------------------------- ElevenLabs (2-dic): mientras queden créditos
# La clave NUNCA va en el repo ni en el chat: variable de entorno ELEVENLABS_API_KEY del entorno en la nube.
# Opcional: ELEVENLABS_VOICE_ID (si no, se elige una voz en español de la cuenta). Al agotarse → Kokoro em_santa.
EL_KEY = os.environ.get("ELEVENLABS_API_KEY", "").strip()
if not EL_KEY and os.path.exists(os.path.expanduser("~/.config/elevenlabs_key")):  # copia local de la sesión (fuera del repo)
    EL_KEY = open(os.path.expanduser("~/.config/elevenlabs_key")).read().strip()
EL_MODELO = os.environ.get("ELEVENLABS_MODEL", "eleven_multilingual_v2")
_EL = {"agotado": not EL_KEY, "restantes": None, "voz": os.environ.get("ELEVENLABS_VOICE_ID")}
ULTIMO_MOTOR = None

def _el_get(path):
    import json as _j, urllib.request as _u
    r = _u.Request("https://api.elevenlabs.io" + path, headers={"xi-api-key": EL_KEY})
    return _j.load(_u.urlopen(r, timeout=30))

def _el_restantes():
    if _EL["restantes"] is None:
        try:
            s_ = _el_get("/v1/user/subscription"); _EL["restantes"] = s_["character_limit"] - s_["character_count"]
        except Exception as e:   # la clave puede no tener permiso de lectura de usuario: se prueba igualmente
            print("ElevenLabs: no puedo leer los créditos:", e, file=sys.stderr); _EL["restantes"] = 10 ** 9
    return _EL["restantes"]

EL_VOZ_DEFECTO = "JBFqnCBsd6RMkjVDRZzb"  # George (voz estándar); la clave de Hugo no tiene permiso para listar voces
if not _EL["voz"] and os.path.exists(os.path.expanduser("~/.config/elevenlabs_voice")):
    _EL["voz"] = open(os.path.expanduser("~/.config/elevenlabs_voice")).read().strip()

def _el_voz():
    if not _EL["voz"]:
        try:
            vs = _el_get("/v1/voices")["voices"]
        except Exception:
            _EL["voz"] = EL_VOZ_DEFECTO; return _EL["voz"]
        def es(v):
            lab = " ".join(str(x) for x in (v.get("labels") or {}).values()).lower()
            return any(k in lab for k in ("spanish", "español", "castilian", "spain", " es"))
        elegida = next((v for v in vs if es(v) and v.get("category") != "premade"), None) or next((v for v in vs if es(v)), None) or vs[0]
        _EL["voz"] = elegida["voice_id"]; print("ElevenLabs: voz", elegida["name"], file=sys.stderr)
    return _EL["voz"]

def _elevenlabs(texto, velocidad):
    import json as _j, urllib.request as _u, urllib.error as _ue
    if _EL["agotado"] or _el_restantes() < len(texto) + 5:
        _EL["agotado"] = True; return None
    body = _j.dumps({"text": texto, "model_id": EL_MODELO, "language_code": "es",
                     "voice_settings": {"stability": 0.4, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True,
                                        "speed": max(0.7, min(1.2, velocidad))}}).encode()
    r = _u.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{_el_voz()}?output_format=pcm_22050", data=body,
                   headers={"xi-api-key": EL_KEY, "Content-Type": "application/json"})
    try:
        pcm = _u.urlopen(r, timeout=120).read()
    except _ue.HTTPError as e:
        msg = e.read().decode(errors="ignore")[:300]
        print("ElevenLabs no disponible, paso a Kokoro:", e.code, msg, file=sys.stderr)
        if e.code in (401, 402, 403, 429) or "quota" in msg: _EL["agotado"] = True
        return None
    _EL["restantes"] -= len(texto)
    return np.frombuffer(pcm, np.int16).astype(np.float32)

def hablar(texto, voz=VOZ_DEFECTO, velocidad=0.95, extra=None):
    global _K, ULTIMO_MOTOR
    texto = pronunciar(texto, extra)
    if not _EL["agotado"] or EL_KEY:
        # ElevenLabs (George): «IA» lo lee «ía» y «Rober» como «Robert» → se le da el texto ya corregido
        t_el = re.sub(r"\bi a\b", "inteligencia artificial", texto).replace("guasap", "WhatsApp")
        import hashlib
        clave = hashlib.sha1(f"{_EL['voz'] or EL_VOZ_DEFECTO}|{EL_MODELO}|{velocidad:.3f}|{t_el}".encode()).hexdigest()
        cache = os.path.expanduser(f"~/.cache/tts_el/{clave}.npy")   # no repetir gasto de créditos con frases ya generadas
        if os.path.exists(cache):
            ULTIMO_MOTOR = "elevenlabs"; return np.load(cache)
        a = None if _EL["agotado"] else _elevenlabs(t_el, velocidad)
        if a is not None and len(a):
            a = _recortar(a); os.makedirs(os.path.dirname(cache), exist_ok=True); np.save(cache, a)
            ULTIMO_MOTOR = "elevenlabs"; return a
    ULTIMO_MOTOR = "kokoro"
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
