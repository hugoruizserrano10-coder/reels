"""Voces del clon «el comercial pesado» (30-nov). Jefa: Piper sharvard (F), comercial: sharvard (M), Paco: davefx grave.
Uso: python3 voz.py carpeta_salida  → voz.wav + voz.json (tiempos por trozo y por palabra)."""
import json, os, subprocess, sys, wave
import numpy as np
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
V = os.path.expanduser("~/voces/")
VOCES = {"jefa": ("es_ES-sharvard-medium", 1, 0.9), "com": ("es_ES-sharvard-medium", 0, 0.9), "paco": ("es_ES-davefx-medium", None, 1.04)}
# (plano, texto, pausa_antes, quién)
TROZOS = [
 ("suelo",      "¡Paco, te llaman!", 0.1, "jefa"),
 ("pantalla",   "Pone: comercial pesado.", 0.15, "jefa"),
 ("fregadero",  "Ni lo cojas. Ese llama todos los días.", 0.2, "paco"),
 ("picara",     "Je, je…", 0.2, "jefa"),
 ("picara2",    "Hoy no, campeón.", 0.1, "jefa"),
 ("contesta",   "¿Sí? ¿Dígame?", 0.25, "jefa"),
 ("com",        "Hola, buenas. ¿Hablo con el señor de la casa?", 0.2, "com"),
 ("seria",      "Soy la recepcionista.", 0.15, "jefa"),
 ("com",        "Vale, vale. Hola, señora recepcionista.", 0.15, "com"),
 ("com_ojos",   "Le llamo de Energías Superahorro.", 0.1, "com"),
 ("paco_asoma", "Ojo, que eso es una técnica.", 0.2, "paco"),
 ("com_ojos",   "Lamentablemente, su factura de la luz va a subir muchísimo.", 0.2, "com"),
 ("susto",      "¡Oh, no!", 0.15, "jefa"),
 ("susto",      "¿Y qué hacemos?", 0.15, "jefa"),
 ("com_heroe",  "¡Tranquila! ¡Yo la timo! Digo… ¡yo la ayudo!", 0.15, "com"),
 ("alivio",     "¡Oh, gracias!", 0.15, "jefa"),
 ("com_ojos",   "Solo necesito su número de contrato.", 0.15, "com"),
 ("dicta",      "Vale. Apunte.", 0.2, "jefa"),
 ("dicta",      "Ese.", 0.2, "jefa"),
 ("dicta",      "O.", 0.25, "jefa"),
 ("dicta2",     "I griega.", 0.25, "jefa"),
 ("com_confuso","¿Una i griega? Los contratos no llevan letras.", 0.2, "com"),
 ("picara",     "Es de los nuevos. Usted siga.", 0.15, "jefa"),
 ("dicta2",     "Te. O. Ene. Te. O.", 0.2, "jefa"),
 ("com_escribe","Qué raro… pero bueno. Ya está.", 0.2, "com"),
 ("picara2",    "Léamelo entero.", 0.2, "jefa"),
 ("libreta",    "Soy… tonto.", 0.35, "com"),
 ("com_enfado", "¡Pues no pienso volver a llamar!", 0.3, "com"),
 ("sonrie",     "Esa era la idea.", 0.2, "jefa"),
 ("otra",       "Fontanería Paco, ¿dígame? ¿Una fuga? Martes a las diez.", 0.6, "jefa"),
 ("paco_asoma2","¿Y a ese sí le das cita?", 0.2, "paco"),
 ("sonrie",     "A los clientes, cita. A los pesados, nota.", 0.2, "jefa"),
 ("cta",        "Soy una recepcionista con inteligencia artificial: cojo tus llamadas, contesto WhatsApp y agendo citas. Veinticuatro horas.", 0.35, "jefa"),
 ("cta",        "Comenta RECEPCIÓN y te monto una.", 0.3, "jefa"),
]
def tts(txt, path, quien):
    voz, spk, ls = VOCES[quien]
    cmd = [sys.executable, "-m", "piper", "-m", V + voz + ".onnx", "--length-scale", str(ls), "-f", path]
    if spk is not None: cmd += ["-s", str(spk)]
    subprocess.run(cmd, input=txt.replace("RECEPCIÓN", "recepción").encode(), check=True, capture_output=True)
    with wave.open(path) as w: sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    if sr != SR: a = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a)
    nz = np.where(np.abs(a) > 300)[0]
    return a[max(0, nz[0] - 200): nz[-1] + 600]
SR = 22050
audio = []; t = 0.0; trozos = []; crudos = []
for i, (pl, txt, pausa, q) in enumerate(TROZOS):
    a = tts(txt, f"{OUT}/t{i}.wav", q); orig = a.copy()
    if q == "paco":  # Paco: más grave y con prisa (como en la serie)
        p = f"{OUT}/t{i}.wav"; r = f"{OUT}/t{i}p.wav"
        with wave.open(p, "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.astype(np.int16).tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af", f"asetrate={SR}*0.86,aresample={SR},atempo=1.22,volume=1.15", r], check=True)
        with wave.open(r) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    if q == "com":  # comercial: un pelín más agudo y «de teleoperador»
        p = f"{OUT}/t{i}.wav"; r = f"{OUT}/t{i}c.wav"
        with wave.open(p, "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.astype(np.int16).tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af", f"asetrate={SR}*1.06,aresample={SR},atempo=1.0,highpass=f=300,lowpass=f=3400,volume=1.3", r], check=True)
        with wave.open(r) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    t += pausa; audio.append(np.zeros(int(pausa * SR)))
    trozos.append({"i": i, "plano": pl, "txt": txt, "q": q, "t0": round(t, 3), "t1": round(t + len(a) / SR, 3), "ratio": len(a) / len(orig)}); crudos.append(orig)
    audio.append(a); t += len(a) / SR
audio.append(np.zeros(int(1.5 * SR))); T = t + 1.5
full = np.concatenate(audio).clip(-32768, 32767).astype(np.int16)
with wave.open(f"{OUT}/voz.wav", "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(full.tobytes())
from faster_whisper import WhisperModel
m = WhisperModel("small", compute_type="int8")
words = []
for tr in trozos:
    o = crudos[tr["i"]] / 32768.0
    o16 = np.interp(np.arange(0, len(o), SR / 16000), np.arange(len(o)), o).astype(np.float32)
    segs, _ = m.transcribe(o16, language="es", word_timestamps=True)
    ws = [w for s in segs for w in s.words]
    guion = tr["txt"].replace("…", "… ").split()
    if ws and len(ws) == len(guion): tiempos = [(w.start, w.end) for w in ws]
    else:
        a0, a1 = (ws[0].start, ws[-1].end) if ws else (0, len(o) / SR); L = sum(len(g) + 1 for g in guion); acc = 0; tiempos = []
        for g in guion:
            ini = a0 + (a1 - a0) * acc / L; acc += len(g) + 1; tiempos.append((ini, a0 + (a1 - a0) * acc / L - 0.03))
    for k, g in enumerate(guion):
        words.append({"tr": tr["i"], "w": g, "t0": round(tr["t0"] + tiempos[k][0] * tr["ratio"], 3), "t1": round(tr["t0"] + tiempos[k][1] * tr["ratio"], 3)})
json.dump({"T": round(T, 3), "trozos": trozos, "words": words}, open(f"{OUT}/voz.json", "w"), ensure_ascii=False, indent=0)
print("T", round(T, 2), "palabras", len(words), "pal/s", round(len(words) / T, 2))
for tr in trozos: print(tr["i"], tr["plano"], tr["t0"], tr["t1"], tr["txt"][:50])
