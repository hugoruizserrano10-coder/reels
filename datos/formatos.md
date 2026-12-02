# Formatos de reel (biblioteca)

Estructuras que funcionan, para variar sin perder lo que da resultado. El generador actual hace el formato A;
los demás se pueden construir ampliando `generador/render.py` (escenas nuevas) cuando los datos digan que el A se agota.

## A. Historia de un cliente perdido → flujo por pasos (el actual)
Basado en el reel de referencia de @marketingconlaurita ("VÉNDELE ESTO A UN DENTISTA POR 3.000 €", 41 s):
- Título fijo arriba en 3 líneas, el número/dinero en naranja. Bajo él: píldora "PASO n · Nombre" + reloj que avanza.
- 0–6 s: escena concreta con hora (23:47, "Lucía manda un audio a su dentista"), la clínica cerrada.
- Giro: "Normalmente ese audio se queda sin respuesta" → mensaje de rechazo ("Ya encontré otro dentista").
- Pasos: Escucha (transcribe) → Entiende (agente con Cerebro/Memoria/Agenda, etiqueta "Urgente") → Agenda (responde con 2 horas,
  crea cita, guarda ficha, manda ubicación) → Reporta (resumen a las 08:00 con 3 pacientes) → Recordatorios.
- Cierre: "Todo en 41 segundos" + "¿Quieres este agente? Comenta AGENDA y te envío el flujo completo".
- Ojo: su público eran **otros vendedores/agencias** ("véndele esto"); el nuestro son los **dueños**. Por eso nuestro gancho habla de obras perdidas.

## B. Error que te cuesta obras (lista, ~20 s)
"3 cosas que hacen que pierdas presupuestos" → 1 contestar al día siguiente, 2 no preguntar zona y plazo, 3 no recordar la visita → "la tercera la arreglamos en 1 minuto".

## C. Antes / después en pantalla partida (~15 s)
Izquierda: el móvil del reformista con 6 mensajes sin leer a las 22:00. Derecha: los mismos, contestados y con 3 visitas en la agenda.

## D. Pregunta directa al dueño (~10–15 s, para enviar)
"¿Cuántos mensajes te llegan mientras estás en obra?" + contador que sube + "Envíaselo a alguien con empresa de reformas".

## E. Demo real grabada (cuando haya cliente o demo en n8n)
Grabación del móvil escribiendo al asistente y su respuesta en tiempo real. Es lo más creíble; necesita a Hugo 1 minuto.

## Cómo analizar reels nuevos
- Hugo sube grabaciones de pantalla a `referencias/`. La tarea de los lunes saca fotogramas cada 1 s con ffmpeg,
  apunta: duración, gancho (qué se ve y se dice en 0–3 s), cuándo cambia la imagen, estructura, CTA, y lo añade aquí como formato nuevo.
- Copiamos estructura, ritmo y tipo de gancho; nunca el vídeo, la música ni los textos.

## F. Palabras gigantes (8–15 s) — `python3 generador/palabras.py historias/<id>.json salida.mp4`
Una palabra o frase enorme por golpe de ritmo, cortes secos, fondos alternos crema/oscuro/naranja, efectos zoom/sube/
sacude/tachar y la palabra clave en naranja con *asteriscos*. Opcional: intro de interrupción con avisos de "Llamada
perdida" cayendo. Sin voz (el ritmo es la música). Al ser tan corto se ve entero y se repite → mucho % visto.
Ejemplo: `historias/ejemplo-palabras-llamadas.json`. Usarlo 1–2 veces por semana alternando con el formato A.

## G. Analogía absurda con giro (25–35 s) — pendiente de generador
Historia ilustrada que no parece anuncio → giro que conecta con el problema del negocio → lista de tareas que se tachan
con ✓ "lo hace sola" → CTA. Se puede hacer con render.py usando tarjetas grandes; pendiente: escenas ilustradas planas.

## H. Lista numerada "N cosas que hace tu recepcionista" (20–30 s)
Números gigantes 01…N, una idea por golpe, pensado para que lo guarden ("guarda este vídeo"). Se puede con palabras.py
(una tarjeta por número) o con render.py.

## Efectos para dar profundidad (vídeo de @annderrey) — ideas para el generador
Zoom rápido de entrada en cada escena (ya: efecto "zoom"), la cámara atraviesa un objeto al cambiar de escena,
pantalla de móvil que se mueve, gráfico que crece con datos, titulares pegados en la pared, garabatos alrededor.

## I. "God's Eye" / HUD de película (clon del 23-nov, @alejavirivera 58x)
Pregunta de incredulidad sobre un globo con paneles HUD → tarjeta-logo (ojo + letras espaciadas + "conectando…") →
vista aérea nocturna con etiquetas y pins por municipio "en directo" → ficha/chat que se rellena → "No solo eso…" con
líneas amarillas tipo rutas de vuelo → CTA. Subtítulos de 1–4 palabras, los clave a dos tonos (Archivo Black en degradado
naranja + Playfair cursiva blanca). Todo b-roll de Mixkit + HyperFrames, sin persona. Plantilla: `clones/alejavirivera-ojo/`
(generar.py + subtitulos.py; se cambian textos de voz.json y se regenera). ~36 s.

## J. "La mayoría hace A / los que saben hacen B" (@marketingconlaurita, 9,7x)
Autoridad → error de la mayoría → qué es B (diagrama dibujado) → pausa "un segundo" en blanco y negro → antes/ahora
("¿quién estaba detrás? Tú") → CTA comenta palabra. Hacerlo con el estilo dibujo (cuento.py/HyperFrames).

## K. "Noticia + patas arriba" con tipografía cinética (clon del 24-nov, @alejavirivera 5,8x)
Noticia en el s 0 sobre b-roll → destello (cielo) → fondo gris oscuro con palabras gigantes en Playfair cursiva verde neón,
una palabra boca abajo, cruces verdes 3D, marca de agua «IA» y cinta tipo cotizaciones → escalada «No solamente… ni… sino
que además ahora…» sobre b-roll de obra → «Y no hablo de A, hablo de B» → la app en oscuro (agenda, tablero por estados,
aviso, recordatorio, mapa con pines por municipio) → CTA con caja de búsqueda que escribe «RECEPCIÓN». Subtítulos: línea
pequeña + palabra clave grande (Inter 900 / Playfair cursiva). Plantilla: `clones/alejavirivera-patas/` (generar.py +
subtitulos.py; cambiar voz.json y regenerar). ~41 s, render HyperFrames ~3 min.

## L. "Antes/ahora" con imagen vieja (clon del 25-nov, @dotcsv 50,8x)
ANTES con look VHS (grano, baja resolución, REC/PLAY, «2023» gigante) y voz «Hace tres años, esto era…» → plano limpio →
destello + «2026» en «Pero tres años más tarde, esto es lo que podemos lograr» → el AHORA nítido (chat que contesta y agenda)
→ «Resultado que viene de… un terremoto» con sacudida → agenda / aviso / recordatorio en tarjetas → pantalla partida
ANTES/AHORA → fondo coral con la enumeración de negocios palabra a palabra y «TODO.» → CTA en coral → marca. Subtítulos de una
línea blanca en negrita. Plantilla: `clones/dotcsv-antes/` (generar.py; cambiar voz.json, el chat y los planos). ~47 s,
render HyperFrames ~4,5 min. Sirve para cualquier negocio: cambiar el ANTES (contestador, agenda de papel, «pulse 1»).

## M. "Acompáñame a…" proceso de oficio en clave absurda (clon del 26-nov, @soyfranciscorivas 734x)
Voz en off pausada de técnico (2,5 palabras/s) sobre planos de trabajo (Mixkit: banco de taller, placa, soldador,
hidrolimpiadora, esponja con jabón, mecánico con tablet, móvil con WhatsApp) y un móvil en HTML que es «el aparato» al que se
le hace el mantenimiento: lleno de llamadas perdidas → ficha técnica en pegatina → buzón lleno y «luego te llamo» → las
notificaciones salen volando con el agua → los mensajes sin contestar explotan como burbujas de jabón → pieza nueva (la
recepcionista, destello verde) → chat que contesta y agenda → «ya no grabé lo demás…» → CTA coral. Subtítulos blancos con
borde negro (estilo CapCut). Plantilla: `clones/franciscorivas-minisplit/` (generar.py; cambiar voz.json, el oficio y los chats).
~56 s, render HyperFrames ~6–7 min. Sirve para cualquier oficio: «la ITV al WhatsApp de un taller», «la revisión del gas al
buzón de un fontanero»…

## N. "Mensaje solemne de villano" en dibujo (clon del 27-nov, @zachking 5,7x / 68,5 M)
Despacho a oscuras con contraluz (monitor azul, estantes con bombillas), personaje con jersey de cuello alto y gorra naranja
con las manos en pico; subtítulo rojo (Inter 900) que se acumula palabra a palabra en el gancho; después, cortes secos y UNA
palabra clave gigante en serif roja (Playfair Display 700, arriba) por golpe, cada una con golpe de graves; plano en silueta
sobre fondo gris con foco para «me llamo…»; giro «mi jefa» = móvil con gorra y corona que se ilumina; montaje rápido de lo que
hace (llamadas / WhatsApps / visitas / 24 horas) y «Síguela» + CTA. Voz davefx lenta (voz_velocidad 1,08), música Mixkit 671
(cinematic thriller) a 0,4. Plantilla: `clones/zachking-mensaje/` (generar.py; cambiar voz.json y PAL). ~28 s, render ~6 min.
Ojo: el tamaño de las palabras se calcula por longitud (min(210, 900/(0,74·letras))) para que no se corten.

## O. "Lanzamiento en blíster" en dibujo (clon del 28-nov, @scrubdaddy 91x / 6,1 M)
Petición en un comentario (tarjeta blanca «Responder al comentario de…») con el personaje en su lío (Paco en la antena) →
«te dijimos que estábamos trabajando en ello» (la jefa en el laboratorio con una caja tapada) → el blíster cae sobre la encimera
con golpe y «¡AQUÍ ESTÁ!» gigante → zoom a cada línea del blíster (resaltado amarillo) con una burbuja redonda que muestra la
situación absurda (regla de tres) → «¡Hemos pensado en todo!» + pegatinas → vuelta al personaje con su blíster en la mano y
«Comenta RECEPCIÓN» (bucle). Blíster naranja arriba / verde abajo, título Archivo Black amarillo con borde azul, burbuja de
plástico con la jefa dentro, insignias redondas. Plantilla: `clones/scrubdaddy-blister/` (voz.py + gen.py). ~39 s, render ~5 min.
Ojo: para escalar un `<g>` de SVG desde un punto usar `svgOrigin: "x y"` (con `transformOrigin` en px se desplaza).

## P. "Teletienda + escalada de desgracias" en dibujo (clon del 29-nov, @liquiddeath 6,25x / 4,9 M)
Fondo de anuncio (brillo morado con rayos girando y destellos) + personaje con el móvil vibrando y la pregunta «¿Alguna vez has
intentado…?» en grande → 6 desgracias encadenadas, cada una con su escena y un rótulo amarillo numerado arriba («1. EL CUADRO
ELÉCTRICO»…), empujón de cámara y su efecto (chispazo, caída, puertas, notificaciones) → remate absurdo con sello rojo («TU
CUÑADO») → «¡Tiene que haber una forma mejor!» en blanco y negro (CSS grayscale) → «La hay.» con la jefa apareciendo en el brillo y
pegatinas de lo que hace → eslogan doble blanco/dorado sobre montañas nocturnas + «Comenta RECEPCIÓN». Voz de locutor serio
(davefx, ~3 palabras/s). Plantilla: `clones/liquiddeath-teletienda/` (voz.py + gen.py). ~41 s, render ~5,5 min.
Ojo: en SVG no animar x/y de un `<g>` que ya tiene `transform` (envolverlo); no encadenar dos `fromTo` sobre el mismo elemento.

## Q. "Meme animado a línea negra con diálogo" (clon del 30-nov, @nutshellanimations 6,9x / 2,8 M)
Fondo blanco, dibujo a línea negra gruesa (solo las gorras naranjas y el mono azul de Paco en color), rótulo rojo fijo «ESPERA AL
FINAL…» (Bangers) + calavera dibujada y debajo la frase en mayúsculas (Comic Neue 700, 54 px) sobre una banda blanca. Un plano por
frase (primeros planos alternos de cada personaje, zoom lento y algún golpe), bocas abierta/cerrada siguiendo las palabras de
whisper, 3 voces Piper (jefa sharvard F, comercial sharvard M con filtro de teléfono, Paco davefx grave). Remate en un objeto
(libreta manuscrita Gochi Hand con subrayado rojo). Plantilla: `clones/nutshell-comercial/` (voz.py + gen.py). ~64 s, render ~3 min
(el más rápido hasta ahora: sin filtros SVG). Revisar con `snapshot --at` antes de renderizar.

## R. "Tres bloques que escalan" a línea negra (clon del 01-dic, @nutshellanimations «Hi Dad» 3,2x / 1,3 M)
- Presentación (protagonista + tres personajes que entran desde abajo) → bloque 1 largo con giro (riña de mentira que acaba en
  cita y descuento; «¿qué pasa aquí?») → bloque 2 corto (cliente normal → cita + WhatsApp) → bloque 3 cortísimo con rótulos de
  sonido en gris (*CLIC* ×2, los tres asomados a la puerta) y remate («¡Bloqueado hasta que se jubile!») → CTA.
- Los bloques se acortan (≈20 s → 11 s → 12 s con efectos): la escalada se acelera. 58,7 s. Proyecto: `clones/nutshell-tres/`.
- Personajes nuevos reutilizables: la abuela Pili (rebeca lila, teléfono fijo) y el cliente normal (camisa verde).

## S. Gag casi mudo «cuando…» con explosión (clon del 02-dic, @ricoanimations0 «breathing», 9x / 3,8 M)
- Fondo crema, rótulo manuscrito fijo arriba (Gochi Hand), 5 planos con tiempos 1,7 / 1,4 / 4,5 / 1,3 / 3,9 s: situación →
  detalle que la empeora (la pantalla llenándose de avisos) → primer plano largo hinchándose (mofletes, ojos rojos, sudor,
  bocadillos que se escapan) → el otro personaje lo provoca («¿Has visto mi WhatsApp?») → explosión encima de él → remate de la
  jefa con voz (única frase) + pegatinas + CTA. 18,6 s. Proyecto: `clones/rico-notificaciones/` (render ~1 min).
- Barato y rápido: sirve como plantilla para la N cuando no hay nada preparado (cambiar rótulo, avisos y lluvia de mensajes).

## T. "Mini historia animada en 2ª persona" (2-dic, pedida por Hugo; estructura de los virales «You are Jensen Huang…»)
- Plantilla: `generador/segunda_persona.py` (tipo `"segunda_persona"` en la historia; `hacer_reel.sh` la despacha). La antigua sigue igual.
- Guion: frases muy cortas en 2ª persona («Eres Rober. Técnico de calderas. Sábado, 22:40…»). Arco: gancho (problema en 2 s) →
  escalada (clienta que no espera, la competencia contesta, contador de clientes perdidos) → giro («Pero espera. Tú tienes una
  recepcionista con IA») → resultado (contesta, entiende, ofrece horas, crea la visita, avisa, recuerda) → remate gracioso → CTA.
  25–40 s, nombres inventados, sin municipios. Cada plano de la historia = una frase; `*palabra*` = palabra clave (naranja en el
  subtítulo y momento del golpe de cámara, del efecto y del sello).
- Escenas: personaje (gestos normal, orgullo, estrellas, sudor, sorpresa, brazos_arriba; `cartel` "400 €"), reloj, movil
  (chat WhatsApp con `chat`, `botones`), cama (dormido / feliz_dormido), aviso (notificación al dueño), competencia
  (`bocadillo`), contador (`de`→`a`), recepcionista (personaje fijo naranja con auriculares), calendario (sello VISITA CREADA), cta.
- Dibujo: cabeza redonda blanca con volumen (degradado + sombra), ojos grandes, cuerpo pequeño con el oficio escrito, extremidades
  de palo, casco del color del oficio; fondos planos azul/lila de noche y blanco-naranja con rayos cuando entra la recepcionista.
- Ritmo: barrido con desenfoque en cada corte + whoosh; zoom lento siempre; `"camara": "golpe"` = zoom de golpe a la cara en la
  palabra clave; `"impacto": true` = temblor + golpe de bajo; planos de más de 1,55 s llevan un corte de encuadre a mitad, así
  ningún encuadre pasa de ~1,75 s (prueba: 31 encuadres, media 1,14 s).
- Subtítulos (v2, 2-dic tarde): Montserrat 900 en mayúsculas (assets_2p/montserrat.ttf, OFL), blanca con contorno negro grueso y
  sombra, 1–3 palabras; la palabra que suena salta dentro de una caja naranja; las palabras clave quedan en amarillo. y=1140.
- Voz (v2, Hugo: «va muy rápido y monótono»): velocidad 1,05, 0,35 s de silencio tras cada frase (0,5 tras «…»), 0,26 s entre
  oraciones de un mismo plano, 0,22 s extra antes de cada golpe; tono algo más alto en preguntas/exclamaciones y más grave en los
  remates, alternando ±1 % en el resto. Usar ¡…! y «…» en el guion para dar energía y suspense.
- Pronunciación: `tts.pronunciar` (IA→«i a», WhatsApp→«guasap», E1, norte.local, €) + `"pronunciacion"` de la historia para
  nombres (Rober→Róber). `tts.revisar_acentos` compara el acento de la voz con la regla ortográfica y el generador imprime
  «AVISO PRONUNCIACIÓN»: si sale alguno, corregirlo en `"pronunciacion"` antes de publicar.
- Audio (v1): voz Kokoro em_santa a 1,1 (`"voz": {"id", "velocidad"}`), whoosh en cada corte, ding de WhatsApp, caja registradora
  (generador/assets_2p/caja.wav, sintetizada), error, brillo, pop; música Mixkit al 0,08; −14 LUFS.
- Render ~4 min (incluye la voz). Primera prueba: historias/2026-12-03-prueba-2p-caldera.json → videos/pruebas/.
- Guion (v3): reglas de «Guiones fáciles de seguir» de GUIA_REEL.md; ejemplo: historias/2026-12-03-prueba-2p-caldera.json.
- Voz: ElevenLabs si existe ELEVENLABS_API_KEY y quedan créditos (generador/tts.py); al agotarse, Kokoro em_santa. La salida dice «voz: …».
- Voz ElevenLabs (2-dic): George (JBFqnCBsd6RMkjVDRZzb), elegida por Hugo; solo para vídeos. Caché en ~/.cache/tts_el (no repite
  gasto). George tiene acento de origen inglés: dice «Robert» por Rober y «ía» por IA → tts manda «inteligencia artificial»; usar
  nombres que pronuncie bien (Paco, Laura, Marta…) y comprobar con la transcripción de whisper antes de publicar.
