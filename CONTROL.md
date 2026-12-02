# Control de calidad antes de publicar (se repasa ~10 min antes, cada reel)

Marcar cada punto como ok / corregido / fallo y guardarlo en `datos/registro.json` → `"control"`.
Los puntos con (*) son obligatorios: si fallan, no se publica.

1. (*) **Investigación hecha**: hoy hay entrada "Análisis AAAA-MM-DD" en `datos/diario.md` (o la de ayer si aún no ha
   corrido), y el reel aplica algo concreto de ella. Si es un clon: tiene `clon_de` y su viral está desmontado en
   `datos/desmontajes/` con ficha rellena.
2. (*) **Gancho**: se entiende en 1–2 s sin sonido y pasa el test PCD de `datos/ganchos.md` (promesa, curiosidad,
   disrupción). Apuntar el tipo de gancho. Si es un clon, el gancho sigue al del viral.
3. (*) **Se entiende**: una idea por escena, cada texto en pantalla el tiempo suficiente para leerlo, nunca dos cosas que
   leer a la vez (reglas "Ritmo y claridad" de `datos/aprendizajes.md`). Mirar la hoja de revisión y 3–4 fotogramas.
4. (*) **Sin errores**: textos sin cortar, sin faltas, horas/nombres/números coherentes entre escenas, el negocio y la
   oferta reales (la recepcionista contesta, ofrece horas, agenda, avisa y recuerda; nada de promesas falsas).
5. (*) **Audio**: lleva música de fondo libre de derechos que se oye (regla 3b del plan); la voz por encima, sin cortes ni
   saturación; efectos en los golpes. Si no lleva voz, que el texto lo cuente todo.
6. (*) **Derechos**: no hay vídeo, música ni voz de otros creadores, salvo extractos que Hugo haya aprobado para ese reel.
7. **Variedad**: no repite tipo de negocio del reel anterior ni negocio + problema de los últimos 14 días; alterna formato
   respecto al reel anterior.
8. **CTA y descripción**: CTA claro al final ("Comenta RECEPCIÓN" o "Envíaselo a…"); descripción con el servicio (SIN municipios ni
   "norte de Madrid": trabajamos en remoto) y 3–6 hashtags sin lugares; coherente con lo que se ve en el vídeo.
9. **Duración y formato**: 1080x1920, entre 7 y 45 s (salvo clon que copie otra duración), última imagen con la marca.
10. **Aprendizaje**: el JSON dice qué se prueba (`variante`) y cambia una sola cosa respecto a la mejor versión.

## Añadidos por la investigación del 27-nov (GUIA_REEL.md)
11. (*) **Fotograma 0** ya muestra la escena absurda en movimiento; sin logo, saludo ni "IA" antes del giro.
12. (*) **Segundo gancho antes de los 10 s** y **regla de tres** en escalada; la recepcionista es el remate.
13. **Subtítulos** de 1–3 palabras en el tercio central (nunca en el 15 % inferior); cambio visual cada 2–4 s con ritmo
    variado; efecto en cada transición; música ≈ −18 dB; máster −14 LUFS.
14. **Final en bucle**: el último fotograma enlaza con el primero; CTA de una sola línea después del remate.
15. Duración objetivo 40–50 s para historias (25 s mínimo); nunca más de 60 s.
16. (*) **Voz Kokoro** (em_santa narrador/Paco, ef_dora mujeres) vía generador/tts.py; si salió Piper por fallo, anotarlo.
17. (*) **Pronunciación**: sin «AVISO PRONUNCIACIÓN» en la salida del generador; nombres propios y siglas revisados (IA = «i a»).
