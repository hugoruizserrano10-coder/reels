"""Voces del clon «la abuela, el cliente normal y el comercial» (01-dic, Paco ep. 5). Jefa: Piper sharvard (F); Pili (la
abuela): sharvard F más aguda, lenta y con temblor; cliente: davefx un pelín agudo; comercial: sharvard M con filtro de teléfono;
Paco: davefx grave; narrador: davefx natural. Trozos «fx» = silencio con rótulo (*CUELGA*).
Uso: python3 voz.py carpeta_salida  → voz.wav + voz.json (tiempos por trozo y por palabra)."""
import json, os, subprocess, sys, wave
import numpy as np
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
V = os.path.expanduser("~/voces/")
VOCES = {"jefa": ("es_ES-sharvard-medium", 1, 0.9), "com": ("es_ES-sharvard-medium", 0, 0.9), "paco": ("es_ES-davefx-medium", None, 1.04),
         "pili": ("es_ES-sharvard-medium", 1, 1.0), "cli": ("es_ES-davefx-medium", None, 0.95), "nar": ("es_ES-davefx-medium", None, 0.92)}
FILTRO = {"paco": "asetrate={SR}*0.86,aresample={SR},atempo=1.22,volume=1.15",
          "com": "asetrate={SR}*1.06,aresample={SR},atempo=1.0,highpass=f=300,lowpass=f=3400,volume=1.3",
          "pili": "asetrate={SR}*1.13,aresample={SR},atempo=0.9,vibrato=f=5.5:d=0.18,volume=1.1",
          "cli": "asetrate={SR}*1.07,aresample={SR},atempo=0.96"}
# (plano, texto, pausa_antes, quién)  — quién "fx": sin voz, el texto sale como rótulo y la pausa es su duración
TROZOS = [
 ("intro",       "Cómo atiende la jefa a la abuela,", 0.05, "nar"),
 ("intro_tres",  "al cliente normal y al comercial pesado.", 0.05, "nar"),
 ("intro_tres2", "Muy diferente.", 0.1, "nar"),
 ("rot_pili",    "La abuela.", 0.25, "nar"),
 ("pili",        "¡Hola, jefa!", 0.15, "pili"),
 ("seria",       "Señora Pili. ¿Ha vuelto a llamar a las tres de la mañana?", 0.15, "jefa"),
 ("pili_pena",   "Fue sin querer, hija.", 0.15, "pili"),
 ("susurro",     "Tranquila. Haga como que la estoy riñendo.", 0.2, "jefa"),
 ("pili_guino",  "Ah, vale, vale.", 0.15, "pili"),
 ("grita",       "¡Que no vuelva a pasar… sin pedirme cita! ¡Mañana a las diez!", 0.15, "jefa"),
 ("pili_drama",  "¡Perdón! ¡Me lo merezco!", 0.15, "pili"),
 ("paco_asoma",  "¿Qué pasa aquí?", 0.25, "paco"),
 ("seria2",      "La estoy riñendo, mira.", 0.15, "jefa"),
 ("paco_asoma2", "¿Riñendo? ¡Si le has dado cita y un descuento!", 0.15, "paco"),
 ("lio",         "Ya… a veces me vengo arriba.", 0.15, "jefa"),
 ("rot_cli",     "El cliente normal.", 0.3, "nar"),
 ("cli",         "Hola, ¿qué tal?", 0.15, "cli"),
 ("seria",       "¿Así que casi llama usted a otro fontanero?", 0.15, "jefa"),
 ("cli_pena",    "Es que no me cogía nadie…", 0.15, "cli"),
 ("grita2",      "¡Pues ahora sí! Jueves a las nueve. Y le aviso por WhatsApp.", 0.15, "jefa"),
 ("cli_ok",      "¡Vale, vale! ¡Perdón!", 0.15, "cli"),
 ("rot_com",     "El comercial pesado.", 0.3, "nar"),
 ("com",         "¡Buenos días! Le llamo de Energías Superahorro…", 0.15, "com"),
 ("cuelga",      "*CLIC*", 0.6, "fx"),
 ("puerta",      "*VUELVE A LLAMAR*", 0.8, "fx"),
 ("com_ojos",    "Perdone, se ha cortado…", 0.1, "com"),
 ("cuelga",      "*CLIC*", 0.6, "fx"),
 ("puerta2",     "*VUELVE A LLAMAR*", 0.8, "fx"),
 ("com_heroe",   "¡Oiga, solo serán cinco minutos!", 0.1, "com"),
 ("grita_cerca", "¡Bloqueado hasta que se jubile!", 0.15, "jefa"),
 ("com_enfado",  "¡Mi comisión!", 0.15, "com"),
 ("puerta3",     "*CLIC*", 0.9, "fx"),
 ("cta",         "Cojo tus llamadas, contesto WhatsApp y agendo citas. Veinticuatro horas.", 0.3, "jefa"),
 ("cta",         "Comenta RECEPCIÓN y te monto una.", 0.3, "jefa"),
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
    if q == "fx":
        trozos.append({"i": i, "plano": pl, "txt": txt, "q": q, "t0": round(t, 3), "t1": round(t + pausa, 3), "ratio": 1.0}); crudos.append(None)
        audio.append(np.zeros(int(pausa * SR))); t += pausa; continue
    a = tts(txt, f"{OUT}/t{i}.wav", q); orig = a.copy()
    if q in FILTRO:
        p = f"{OUT}/t{i}.wav"; r = f"{OUT}/t{i}f.wav"
        with wave.open(p, "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.astype(np.int16).tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af", FILTRO[q].format(SR=SR), r], check=True)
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
    if tr["q"] == "fx": continue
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
