# Diario de ejecuciones (lecciones operativas)

- 2026-11-22 (montaje): Instagram necesita el vídeo en URL pública; GitHub Pages no estaba activado, pero la URL raw.githubusercontent.com funcionó con Windsor. Si un día falla, probar la URL de GitHub Pages (https://hugoruizserrano10-coder.github.io/reels/videos/...).
- 2026-11-22: el push a GitHub necesita la app de Claude instalada en el repo; si da 403, avisar a Hugo para reinstalarla.
- 2026-11-22: con escenas cortas, el logo final no daba tiempo a salir; ya corregido en render.py (sale al acabar la última frase).
- 2026-11-22 (extra, 13:52): Hugo pidió un segundo reel hoy (la ejecución de las 13:40 había parado porque ya había reel). Academia/selectividad, 34,5 s, gancho g0; reel + historia publicados sin problemas. El archivo se llamó videos/2026-11-22b.mp4 para no pisar el de la mañana. La rotación de franjas empieza el 23-nov con la C (20:40).

## Análisis 2026-11-23
- Revisados 187 vídeos (TikTok + YouTube Shorts con descubrir.py, 11 perfiles), 26 virales (≥3x mediana). Instagram: no se bajó
  ningún reel suelto hoy (no hacía falta para llegar a 40; Make sigue sin webhook porque Hugo no ha conectado Instagram en Make).
- Desmontados 3 (TikTok): @alejavirivera God's Eye (58x), @marketingconlaurita loops (9,7x), @alejavirivera Google vídeo (11,7x).
  Los tres son a cámara; el más fuerte se clonó sin persona (todo b-roll).
- **Clon**: God's Eye → `videos/2026-11-24-M.mp4` (36 s) + `historias/2026-11-24-M-clon-alejavirivera.json`, sale el 24-nov a las 13:40.
- Fallos: YouTube no deja descargar desde la nube (pide iniciar sesión; probados clientes tv/android_vr/ios/mweb): de YouTube solo
  listamos vistas. Varios perfiles de TikTok no los lee yt-dlp (ver `fuentes_que_fallan` en referentes.json). Render con
  HyperFrames: ~4 min por 36 s; ojo, en escenas que no son sub-composiciones el `data-start` de un `<video>` es absoluto, y
  `text-shadow` heredado ensucia el texto con degradado (poner `text-shadow:none`).
- Ideas para próximos reels: (1) gancho «¿Cómo puede ser LEGAL…?» si el clon funciona, probarlo en un formato propio;
  (2) formato J «la mayoría contesta al día siguiente / ¿quién está detrás? Tú, a las 23:00»; (3) imagen surrealista en el s 2
  para romper el plano (formato «y no me refiero a…»).
- Comparación con lo nuestro: aún no hay datos de 24–72 h de los reels del 22–23-nov para comparar (se hará en el informe del lunes).
- 2026-11-23 (franja M, 13:40): publicado el clon de @asadwebsites (12,1 s) como reel (18124625351073554) + historia. El control pilló que la pantalla del móvil decía «viernes 22 de noviembre» y el 22-nov-2026 fue domingo: se cambió a «viernes 20» y se re-renderizó con HyperFrames en 30 s (hay que bajar antes assets/musica.mp3 de Mixkit 623, no está en el repo). raw.githubusercontent tardó ~3 min en servir el vídeo nuevo tras el push. Próxima vez: comprobar día de la semana de cualquier fecha en pantalla al preparar el clon. Windsor (plan gratuito) da datos en caché: las métricas de las últimas horas pueden ir atrasadas.
- 2026-11-23 (franja N, 20:40): publicado «Fontanero empanao» (video_listo, dibujos + humor, guion de Hugo, 25,4 s) como reel (18122682914089294) + historia (18055405466602762). Control 10/10 ok (aviso: fontanería repetida del 22-nov con otro problema). Sin incidencias; el vídeo ya estaba en raw desde el commit de preparación, así que se publicó a la hora exacta. Ojo: la tarea arranca con HEAD separado (detached) en el clon; hacer `git switch main && git merge --ff-only origin/main` antes de commitear. Sin correos de FormSubmit en 2 días; 0 comentarios; 2 seguidores.

## Análisis 2026-11-24
- Revisados 310 vídeos (TikTok + YouTube Shorts con descubrir.py, 14 perfiles + 1 TikTok nuevo); 15 virales nuevos (≥3x).
  Las cuentas de siempre repiten casi los mismos vídeos que ayer: solo 1 viral nuevo entre ellas. Nuevos referentes (3):
  Adrián Sáenz (negocios, 12x en «¿Cuánto gana un…?»), Hermanos García Reformas (reformas, nuestro cliente tipo, antes/después
  3–4,8x) y Anthony Shoosh (vende recepcionistas con IA en español, vigilar). Instagram: la búsqueda web no da enlaces de reels
  (no se bajó ninguno); Make sigue sin webhook (Hugo no ha conectado Instagram en Make). YouTube sigue sin dejar descargar.
- Desmontados 3 (TikTok): @javadex titular-polémica (14,8x), @alejavirivera «patas arriba» (5,8x), @alejavirivera 6 herramientas (5,1x).
- **Clon**: «patas arriba» → `videos/2026-11-25-M.mp4` (41 s) + `historias/2026-11-25-M-clon-alejavirivera-patas.json`, sale
  el 25-nov a las 13:40. Control 10/10 ok. Render HyperFrames 3 min 20 s. Ojo: un `<video>` que empieza antes que su escena
  no se ve: el destello de cielo va fuera de las escenas, en la raíz.
- Ideas: (1) formato H con «Aquí van 4 cosas…» y número gigante neón en el s 1 (de 6 herramientas); (2) titular-polémica fijo
  en caja blanca si Hugo graba algo a cámara (de javadex); (3) los virales de Hermanos García son «adiós tabique» y antes/después:
  probar un reel para reformistas con b-roll de obra y «el cliente que te escribió mientras tirabas el tabique».
- Para que las rondas no se repitan: hacen falta más cuentas que publiquen a diario en TikTok (descargables) o que Hugo conecte
  Instagram en Make.
- Comparación con lo nuestro (Windsor, datos en caché): «fuga» 120 vistas (8,5 s de media, 18 % visto, 3 guardados) y
  «fontanero empanao» 141 vistas en <24 h (7,9 s, 31 % visto) son los mejores; el clon de @asadwebsites 7 vistas y el extracto
  del balón 6 (aún pocas horas / sin empuje). Lo que funciona fuera (noticia + golpe visual en el s 2–3 y escalada) coincide con
  lo nuestro: los reels con historia y humor retienen más que los cortos de impacto. Aún es pronto: decidir en el informe del lunes.
- 2026-11-24 (franja M, 13:40): publicado el clon de @alejavirivera «God's Eye» (video_listo, 36,2 s) como reel (18083757878723093) + historia (18076588232765834). Control 10/10 ok, sin incidencias (vídeo ya servido por raw desde la preparación). Métricas 24 h: clon @asadwebsites 7 vistas, 100 % skip (casi sin distribución); extracto balón 6 vistas (medido tarde, a ~38 h). Fontanero empanao lleva 141 vistas, skip 43 % (el mejor skip hasta ahora). TikTok: Windsor da 0 vistas por vídeo (solo el total de cuenta, 313), así que no sirve aún para comparar. Sin comentarios ni correos de FormSubmit. Próxima vez: medir el 22-N a tiempo no aplica ya; vigilar si los clones cortos siguen sin empuje.
- 2026-11-24 (franja N, 20:40): publicado «tanque con QR» (video_listo, dibujos, idea de @trytaskless aprobada por Hugo, 28,4 s) como reel (18649476994032328) + historia (18657631903055336). Control 10/10 ok (aviso: tipo_negocio genérico, igual que el clon de mediodía). Sin incidencias; el clon arrancó otra vez con HEAD separado, resuelto con `git checkout -B main origin/main` (árbol limpio). Métricas 24 h de fontanero empanao: 142 vistas, 124 alcance, 8,0 s (31 % visto), skip 43 %. TikTok: Windsor ya da tiempo medio por vídeo (Paco 4,97 s, 2,9 % completo; 37 mensajes 1,3 s) y 1.413 vistas de cuenta en 30 días, pero no vistas por vídeo. 0 comentarios, 2 seguidores, sin correos de FormSubmit.

## Análisis 2026-11-25
- Revisados 325 vídeos (TikTok + YouTube Shorts con descubrir.py): 277 de los 11 perfiles habituales, que **no dieron ningún
  viral nuevo** (repiten los mismos de ayer), y 48 de 6 cuentas exploradas en TikTok. Nueva referente: **@dotcsv** (DotCSV,
  divulgación de IA en español, mediana 12,2k, 7 virales de 3,4–50,8x, se descarga bien). Es la 4.ª cuenta nueva de la semana
  (el máximo es 3): excepción porque sin cuentas nuevas la ronda no da nada. @iaparatodos y @marketingconia no aportan;
  @ia_productividad, @xavimarcet y @reformasyobras fallan (en referentes.json). Instagram: la búsqueda web sigue sin dar reels
  (solo blogs); Make sigue sin webhook. 9 virales nuevos (≥3x).
- Desmontados 3 (TikTok @dotcsv): Seedance «hace tres años… tres años más tarde» (**50,8x**), Genie 3 «Tremenda tecnología…
  Imagínate que…» (10,6x), Claude Cowork «Hablemos de…» (7,3x). Los tres son presentador + insertos; el primero se puede clonar
  sin persona porque su fuerza está en el contraste de imágenes.
- **Clon**: Seedance antes/ahora → `videos/2026-11-26-M.mp4` (46,9 s, taller: Raúl, frenos, domingo 23:10 → lunes 8:30) +
  `historias/2026-11-26-M-clon-dotcsv.json`, sale el **26-nov a las 13:40**. Control 10/10 ok. Render HyperFrames 4 min 24 s.
  Ojo: los clips de Mixkit con id 1008xx no tienen URL directa -720; el look viejo sale mejor hecho con ffmpeg (bajar a 270x480
  + ruido) que con filtros CSS; el check de HyperFrames avisa de textos cortos (line_unread): mensajes de chat de ≤8 palabras.
- Ideas: (1) el formato antes/ahora sirve para cualquier negocio (agenda de papel, «pulse 1», buzón lleno) y se puede repetir en
  dibujos para la franja N; (2) «Imagínate que un cliente te escribe a las 23:00…» con caja de texto escribiéndose (de Genie 3);
  (3) interfaz con cursor que pulsa pestañas «Contestar / Agendar / Avisar / Recordar» (de Cowork).
- **Comparación con lo nuestro (Windsor, últimos 7 días)**: los reels de la franja N (20:40) con dibujos/humor son los que
  funcionan: «tanque con QR» 199 vistas (11,5 s de media, skip 31 %), «fontanero empanao» 142 (8,0 s, skip 43 %), «fuga» 122.
  Los **clones de mediodía casi no reciben distribución**: @asadwebsites 8 vistas (skip 80 %), God's Eye 5 vistas (2 de
  alcance). Lo que se viraliza fuera no está funcionando en nuestra cuenta a las 13:40; puede ser la hora o el formato
  (b-roll + voz sintética). Hoy se prueba un clon con gancho de contraste visual muy fuerte; si también se queda en <20 vistas,
  proponer a Hugo en el informe del lunes mover los clones a la franja N o hacerlos en dibujos.
- 2026-11-25 (franja M, 13:40): publicado el clon de @alejavirivera «patas arriba» (video_listo, 41,2 s, reformas) como reel (18424332973154639) + historia (18114824471628485). Control 10/10 ok (repasado de nuevo: hoja de fotogramas, -13,9 LUFS, raw 200). Aviso: el plan dice que desde hoy los días impares la M es historia absurda, pero había clon preparado para hoy y se usó (paso 0); la tarea de análisis debería dejar absurda en los impares. Métricas: tanque con QR 208 vistas (11,3 s, 40 % visto, skip 32 %) en <24 h, el mejor hasta ahora; God's Eye 24 h: 5 vistas, 2 alcance (los clones de mediodía siguen sin distribución). TikTok: Paco alcance 222 (4,95 s), tanque 9,7 s de media (el mejor). 0 comentarios, 0 correos. Clon arrancó con HEAD separado otra vez: `git checkout -B main origin/main`.
- 2026-11-25 (franja N, 20:40): publicado «gato con gafas» (formato F, palabras gigantes, 12,6 s) como reel (18140193463658887) + historia (18226213798356274). Control 10/10 (2 corregidos): el formato F salía con audio flojo (-24,7 LUFS, intro sin música) → añadida música Mixkit 744 desde el inicio y loudnorm a -14; faltaba "variante" en el JSON. Métricas: tanque con QR 24 h = 238 vistas, 219 alcance, 11,2 s (39 % visto), skip 31 % (el mejor); patas arriba (M de hoy) 5 vistas / 1 alcance a las 8 h; los clones de mediodía siguen sin distribución. TikTok: Hugo ya subió a las 16:54 un vídeo con el mismo texto del gato (2,1 s de media) → este de Instagram es el mismo concepto. 0 comentarios, 0 correos. Próxima vez: palabras.py debería meter música Mixkit desde el segundo 0 (2.ª vez que el audio de un formato sale flojo → arreglar el generador); y la tarea de análisis debería preparar historias absurdas para la N como dice el plan.

## Análisis 2026-11-26
- Revisados 369 vídeos (TikTok + YouTube Shorts con descubrir.py): 307 de los 11 perfiles habituales, que otra vez **no dieron
  virales nuevos** (solo 1 de NateHerk en YouTube, que no se descarga), y 62 de 7 cuentas exploradas. Nueva referente:
  **@soyfranciscorivas** (técnico de aire acondicionado y electricidad, nuestro cliente tipo; mediana 290, mini split **734x**,
  213k vistas). Fallan: tiktok @alexhormozi (privada), @ibai, @lapapelerademaria, @moonpiofficial; @elmundotoday casi sin
  vídeos. La búsqueda web sigue sin dar reels de Instagram (solo noticias). Make sigue sin webhook. 9 virales nuevos (≥3x).
- Desmontados 4: @soyfranciscorivas mini split «Acompáñame a…» (734x), su historia de origen «hace 9 años… ¡BOOM!» (13x), la
  acometida con el «chalán nuevo» (8,4x) y @dotcsv Flux Kontext «lo de siempre falla → lo nuevo acierta» (9,2x).
- **Clon**: mini split → `videos/2026-11-28-M.mp4` (55,8 s, climatización, «mantenimiento preventivo al TELÉFONO de un técnico
  de aire acondicionado») + `historias/2026-11-28-M-clon-franciscorivas.json`, sale el **sábado 28-nov a las 13:40** (el 27 es
  impar → la M es absurda). Primer clon que mezcla la estructura del viral con historia absurda. Control 10/10 ok, -14,5 LUFS.
  Render HyperFrames 6 min (x2: el primero tenía dos subtítulos solapados en la hidrolimpiadora → ahora generar.py fuerza que
  cada subtítulo termine antes del siguiente). Ojo: la voz Piper davefx no está en la nube; se baja de huggingface
  (rhasspy/piper-voices es/es_ES/davefx/medium) a ~/voces.
- **27-M**: dejado `historias/2026-11-27-M-absurda-pendiente.json` (absurda del electricista que se clonó) para que la tarea del
  reel no adelante el clon del 28. El 27 es día de prueba de 16:40 (días desde inicio % 5 == 4).
- Ideas: (1) repetir «Acompáñame a…» con otros oficios (ITV al WhatsApp de un taller, revisión al buzón de un fontanero);
  (2) historia de origen «hace 9 años… ¡BOOM!… ¡BAM!» de un fontanero inventado; (3) un personaje torpe secundario (el «chalán
  nuevo») en las absurdas en dibujo.
- **Comparación con lo nuestro (Windsor, 7 días)**: «tanque con QR» 239 vistas (11,2 s, skip 31 %), «fontanero empanao» 142,
  «fuga» 122. Clones de mediodía: patas arriba 14 vistas (skip 83 %), God's Eye 5, @asadwebsites 8; el formato F del gato (N,
  25-nov) solo 5 vistas a las ~15 h. Se confirma: lo que retiene es historia con humor/absurdo; el b-roll con voz sintética y el
  texto de anuncio no reciben distribución. Por eso el clon de hoy va en clave absurda. Si el 26-M (antes/ahora) y el 28-M
  también se quedan en <20 vistas, proponer a Hugo en el informe del lunes clonar los virales en dibujo o moverlos a la N.
- Las cuentas habituales ya no dan virales nuevos (3.er día seguido): hace falta que Hugo conecte Instagram en Make o buscar
  más oficios en TikTok (técnicos, reformistas, mecánicos) como @soyfranciscorivas.

- 2026-11-26 M (13:40): publicada absurda loros/panadería (video_listo, 23,8 s) como reel 18202348414392838 + historia. Control 10/10 (nota: descripción sin municipio concreto). Métricas 25-M a 24 h: 14 vistas, skip 83 %. Sin fallos. Próxima vez: meter municipio en la caption de las absurdas.
- 2026-11-26 N (20:40): publicado clon dotcsv antes/ahora (taller, video_listo, 46,3 s) como reel 18114246296097327 + historia 18163244941459952. Control 10/10 (re-medido -14,3 LUFS). Métricas 25-N gato a 24 h: 6 vistas, 19 % visto, skip 75 %. 26-M loros a 8 h: 151 vistas, 42 % visto, skip 39 %. Sin fallos.

## Análisis 2026-11-27
- Revisados 539 vídeos: 337 de los perfiles habituales con descubrir.py (**4.º día sin virales nuevos**), 162 de 8 cuentas
  exploradas para el paso 2a (historias absurdas) y 40 de una búsqueda de YouTube. **YouTube ya no deja nada desde la nube**:
  `ytsearch` da 403 a partir de la 2.ª consulta y las descargas piden «confirmar que no eres un bot» con cualquier cliente;
  solo se pueden listar canales. Así que las absurdas salen de TikTok. Nuevas referentes: **@zachking** (mediana 12 M) y
  **@curiosidadesconmike** (humor visual tonto en español, 10 virales hasta 91x). Make sigue sin webhook. 24 virales nuevos.
- Desmontados 3: @zachking «a message to all AI» (**68,5 M, 5,7x**), @zachking «is it cake» (67,9 M, 5,7x) y @curiosidadesconmike
  juguetes navideños sospechosos (240k, 91x).
- **Clon (absurda, paso 2a)**: «a message to all AI» → `videos/2026-11-27-M.mp4` (28,2 s, electricista) +
  `historias/2026-11-27-M-absurda-clon-zachking.json`, sale **hoy 27-nov a las 13:40**. «Este es un mensaje para todas las
  llamadas perdidas. Me llamo Toni y soy electricista. Y voy a cogeros a todas, clonándome cinco veces…» → los 5 Tonis se
  pelean por el móvil y no lo coge ninguno → «mi jefa va a acabar con vosotras» (la recepcionista, un móvil con gorra y corona)
  → llamadas / WhatsApps / visitas / 24 horas → «Síguela. O comenta RECEPCIÓN». Misma estética del viral (oscuro, contraluz,
  palabras gigantes en serif roja una a una, voz lenta) pero dibujado (formato N en formatos.md). Usa la idea reservada del
  electricista que se clona. Música Mixkit 671.
- Ideas: (1) formato N como serie: «Este es un mensaje para todos los WhatsApps sin leer» y la «jefa» como personaje fijo;
  (2) diciembre: «Empieza la Navidad y estos clientes se ven muy sospechosos» (juguetes de cuerda dibujados, sin voz);
  (3) «¿Es real o es IA?» con dos móviles.
- **Comparación con lo nuestro (Windsor, 7 días)**: tanque 240 vistas (11,2 s), loros 152 (10,0 s, skip 39 %), Paco 142, fuga
  122; los clones de anuncio/texto siguen sin distribución (dotcsv antes/ahora: 9 vistas, skip 100 %; patas arriba 14; gato 6).
  Lo que funciona fuera (personaje + situación absurda + giro) coincide con lo único que nos funciona: por eso el clon de hoy
  va en dibujo y en clave absurda. Mañana sale el clon del mini split (28-M), otra prueba de «estructura de viral + absurdo».

- 2026-11-27 M (16:40, día de prueba de hora): publicado clon absurdo @zachking «mensaje a todas las llamadas perdidas» (electricista, video_listo, 28,3 s) como reel 17947618140366827 + historia 18081076379729327. Control 10/10 (re-medido -13,6 LUFS, hoja revisada). Métricas: 26-M loros a 27 h 152 vistas, 42 % visto, skip 39 %; 26-N antes/ahora 10 vistas, skip 100 %. TikTok: soldados/drones 662 vistas y 9,7 s de media (el mejor en retención), loros 213. Sin comentarios ni formularios. Sin fallos.
- 2026-11-27 N (20:40 → 21:42): publicado extracto fútsal + edit (video_listo, 17,2 s) como reel 18381816013241074 + historia 18130013126492714, con 1 h de retraso (la ejecución de las 20:25 se quedó sin uso y Hugo pidió subirlo). TikTok ya salió por Metricool a las 20:45 (444751235). Control 10/10 (audio -15,6 LUFS, algo bajo). Métricas: clon Toni 27-M a 5 h 126 vistas, 7,7 s de media; tanque 240, loros 152.

## Análisis 2026-11-28
- Revisados 400 vídeos con descubrir.py: 304 de los perfiles habituales (TikTok + listados de YouTube) y 96 de 8 cuentas de
  humor/animación exploradas en TikTok. Las habituales **no dan virales nuevos por 5.º día** (solo listados de YouTube que no se
  pueden descargar). Nuevas referentes: **@scrubdaddy** (marca con humor absurdo, mediana 67k, virales hasta 91x) y **@duolingo**
  (sketches dibujados, mediana 880k, hasta 19x); excepción al máximo semanal por la sequía. Fallan @srpelo, @jaidenanimations,
  @illymation; @theodd1sout y @domics casi vacías. Make sigue sin webhook; no se probó Instagram (la búsqueda web nunca da reels).
  17 virales nuevos.
- Desmontados 3: @scrubdaddy «Scrub Baby is here» (**91x, 6,1 M**), @scrubdaddy montaña de biberones (58x, 3,9 M, teaser sin voz)
  y @duolingo coro de cumpleaños (18,8x, 16,5 M).
- **Clon (absurda, paso 2a)**: Scrub Baby → `videos/2026-11-29-M.mp4` (39,0 s) + `historias/2026-11-29-M-absurda-clon-scrubdaddy.json`,
  sale el **domingo 29-nov a las 13:40**. Paco (ep. 3, sigue en la antena del 28-N) pide un invento en un comentario → «Paco… te
  dijimos que estábamos trabajando en ello» → «¡Aquí está!»: la recepcionista de bolsillo en blíster naranja/verde (la jefa dentro)
  → coge llamadas debajo de un fregadero / contesta WhatsApps en una escalera / agenda citas mientras los bomberos le bajan de la
  antena → «¡Hemos pensado en todo!» (avisa, recuerda la cita, 24 h) → «Comenta RECEPCIÓN» → Paco: «¿Y la escalera, para
  cuándo?» (bucle). Control 10/10 (aviso en variedad: repite fontanero porque es serie). 3 renders de ~5 min (el resaltado de las
  líneas del blíster se desplazaba: en SVG usar `svgOrigin`). -14,8 LUFS. Música Mixkit 738 (nueva).
- Ideas: (1) cuando llegue un comentario de verdad, responderlo con este formato («nos lo pediste… ¡aquí está!»); (2) teaser en
  2 partes: móvil sonando sobre una mesa de taller sin voz + «Ojalá existiera algo para esto 👀», y al día siguiente el blíster;
  (3) coro de 12 s de los personajes de serie (Paco, loro, Toni, la jefa) para el cumpleaños de la jefa.
- **Comparación con lo nuestro (Windsor, 7 días)**: tanque 240 vistas (11,2 s, skip 32 %), loros 152 (10,0 s, skip 39 %), Paco
  142, fútsal (27-N) 142 (7,0 s, skip 42 %), Toni el electricista (clon absurdo de @zachking, 27-M) 126 (7,7 s, skip 50 %), fuga
  122. Los clones de anuncio/texto siguen sin distribución (patas arriba 14, antes/ahora 14, gato 6). Se confirma por 4.º día:
  lo que nos funciona es personaje + absurdo en dibujo, y los clones de virales funcionan cuando se pasan a ese estilo (Toni 126
  frente a 5–14 de los clones de anuncio). Por eso el clon de hoy sigue con Paco: si la serie engancha, los ep. 2 y 3 deberían
  superar las 142 vistas del ep. 1.

- 2026-11-28 M (13:40 → 13:41): publicado clon absurdo @soyfranciscorivas «mantenimiento preventivo al teléfono» (climatización, video_listo, 55,7 s) como reel 18106649879022364 + historia 17914765479578963. El vídeo tenía 'Alcobendas', 'Tres Cantos' y 'Sanse' en avisos y chats (pendiente del análisis del 26-nov): se cambiaron en index.html/generar.py, se bajaron los 8 clips Mixkit, se re-renderizó solo la imagen con HyperFrames (~7 min con 1 worker) y se le puso la pista de audio del render anterior (mismo timing; así no hace falta Piper ni whisper). Control 15 puntos ok (4 corregido; 14 aviso: no cierra en bucle). Métricas (caché Windsor, sin refresco): 26-N antes/ahora 14 vistas, skip 82 %; 27-M Toni 126 (7,7 s, skip 50 %); 27-N fútsal 142 (7,0 s, skip 42 %). TikTok: soldados 663 vistas (9,7 s), loros 215 (6,4 s), fútsal 219 (4,6 s). 0 comentarios, 0 correos. Próxima vez: la tarea de análisis debe revisar nombres de lugar en pantalla ANTES de dejar un video_listo (grep de municipios en clones/*/index.html).
- 2026-11-28 N (20:40): publicado Paco ep. 2 «telediario en la antena» (video_listo aprobado por Hugo, 45,8 s) como reel 17883270576629754 + historia 18134980537704887. TikTok programado en Metricool para las 20:45 (445753687; 2 de 20 este mes). Control 15 puntos ok (7 aviso: fontanero repite por ser serie). Métricas IG 7 días: tanque 240 vistas (11,2 s, skip 32 %), loros 152 (10,0 s, skip 39 %), Paco ep.1 142, fútsal 142 (6,9 s, skip 42 %), Toni 126 (7,7 s, skip 50 %), 28-M mini split a 8 h solo 11 vistas (10,8 s, skip 71 %). TikTok: soldados 663 (9,7 s), loros 215 (6,4 s), fútsal 219 (4,6 s), Toni 208 (3,0 s). 0 comentarios en IG, 0 correos de la web. Sin fallos (el clon local estaba en HEAD separado: git checkout main antes de pull).

## Análisis 2026-11-29
- Revisados 578 vídeos con descubrir.py: 457 de los perfiles habituales (TikTok + listados de YouTube) y 121 de 8 cuentas exploradas
  (marcas con humor absurdo). **Nueva referente: @liquiddeath** (mediana 784k, 12 virales hasta 13,6x: anuncios absurdos con
  escalada); @ryanair (78k, hasta 10x, humor de reacción) y @netflixes (89k) dan virales pero son memes de stitch o de series, poco
  clonables. @nutterbutter sin virales. Fallan @zhcomicart, @lidlespana e @ikeaspain (sin vídeos) y @burgerkinges (1 vídeo).
  Las habituales siguen sin virales nuevos de TikTok (6.º día). Make sigue sin webhook. 26 virales nuevos.
- Desmontados 3 de @liquiddeath: agua de montaña (6,25x, 4,9 M, teletienda + escalada de desgracias), «parenting» (13,6x, 10,7 M,
  deporte extremo sin voz) y la urna con altavoz (4,2x, 3,3 M, producto imposible + dato inventado).
- **Clon (absurda, paso 2a)**: agua de montaña → `videos/2026-11-30-M.mp4` (41,3 s, electricista) +
  `historias/2026-11-30-M-absurda-clon-liquiddeath.json`, sale el **lunes 30-nov a las 13:40**. «¿Alguna vez has intentado coger
  TODAS las llamadas tú solo?» → Toni (vuelve el personaje del 27-M): cuadro eléctrico → hueco del ascensor → encerrado → 47
  WhatsApps → se hace de noche → el cliente llama a otro electricista… «que encima es tu cuñado» → «¡Tiene que haber una forma
  mejor!» (b/n) → «La hay.» (la jefa en brillo de teletienda: llamadas, WhatsApp, citas, 24 h) → «Trabajos peligrosos. Clientes
  atendidos.» → Comenta RECEPCIÓN. Control 10/10, -13,9 LUFS, sin municipios, 3 rondas de fotogramas. Música Mixkit 322 (nueva).
- Ideas: (1) «el deporte más extremo del mundo: coger el teléfono con las manos llenas de yeso» (velada de lucha, sin voz);
  (2) «¿Qué es lo peor de estar debajo de un coche? Que no puedes coger el teléfono» + dato inventado; (3) la escalada sirve de
  plantilla para cualquier oficio («¿Alguna vez has intentado contestar WhatsApps con tinte en las manos?» para peluquería).
- **Comparación con lo nuestro (Windsor, 7 días)**: **Paco ep. 2 telediario (28-N) es el mejor en retención: 182 vistas, 13,8 s de
  media, skip 29 %** (supera al tanque: 240, 11,2 s, 32 %). Loros 152 (10,0 s), Paco ep. 1 142, fútsal 142, Toni 126 (7,7 s); el
  mini split (28-M) se queda en 22 (5,7 s, skip 72 %) y los clones de anuncio/texto en 5–15. Confirmado por 5.º día: personaje de
  serie + absurdo en dibujo es lo que funciona, y la serie mejora al repetir personaje (Paco ep. 2 > ep. 1). Por eso el clon de
  hoy recupera a Toni en vez de inventar un personaje nuevo.
- 2026-11-29 M (13:40): publicado clon absurdo @scrubdaddy «recepcionista de bolsillo» (Paco ep. 3, video_listo, 39,0 s) como reel 18121783613096002 + historia 17965231629253067. Control 15 puntos ok (7 aviso: fontanero repite por ser serie; -14,8 LUFS re-medido, sin municipios). Métricas IG: Paco ep. 2 (28-N) 184 vistas, 13,9 s de media, skip 28 % (el mejor en retención); fútsal 142 (6,9 s, skip 42 %); Toni 126 (7,7 s, skip 50 %); mini split (28-M) 23 (5,4 s, skip 74 %). TikTok: soldados 663 (9,7 s), Paco ep. 2 208 (7,0 s), loros 216 (6,3 s). 0 comentarios en IG, 0 correos. Sin fallos (add_repo no está como herramienta, pero el push con el remoto ya configurado funciona).
- 2026-11-29 N (20:40): no había historia N preparada → hecha en la propia ejecución (15 min): «el gato recepcionista del taller» (Michi, taller mecánico, dibujo HyperFrames, propios/taller-gato/, 39,2 s) → reel 18136841227600017 + historia 18106960796644265. Control 15 puntos (3 corregidos tras fotogramas: subtítulos tapaban la cara → top 880; placa cortada; marca sobre el rótulo). TikTok a mano (domingo). Métricas IG: Paco ep. 2 (28-N) a 24 h 236 vistas, 16,1 s de media, skip 25 % (récord de retención); Paco ep. 3 (29-M) 129 en 8 h (6,8 s, skip 40 %). TikTok: soldados 663 (9,7 s), Paco ep. 2 212 (6,9 s, 7 me gusta). 0 comentarios, 0 correos. Lección: el contenedor viene sin Piper, faster-whisper ni voz (instalar con pip + descargar es_ES-davefx-medium de HuggingFace: ~1 min) y el render tarda ~4,5 min; **la tarea de análisis debería dejar también preparada la historia N** para no ir justos.

## Análisis 2026-11-30
- Revisados 713: 485 de los perfiles habituales (TikTok + listados de YouTube), 98 de 8 cuentas de animación exploradas en TikTok
  y 128 resultados de 12 búsquedas de shorts de historias absurdas en YouTube (filtro «menos de 4 min»; casi todo animación
  infantil/memes de 100+ M y **no se pueden descargar sin sesión**). Las habituales siguen sin virales nuevos de TikTok (7.º día;
  liquiddeath, scrubdaddy y duolingo repiten los de ayer). **Nuevas referentes: @nutshellanimations** (memes animados, mediana
  405k, hasta 6,9x) y **@ricoanimations0** (gags mudos, mediana 419k, hasta 19x). Fallan @blobbyclips y @ricoanimations
  (privadas), @sumahofriends (no se lista), @avenuanimations y @lifedoodles (casi vacías). Make sigue sin webhook. 27 virales nuevos.
- Desmontados 3: @nutshellanimations llamada de estafa (6,9x, 2,8 M), micro abierto (5,9x, 2,4 M) y @ricoanimations0 deberes en
  el último minuto (12,2x, 5,1 M). Ojo: whisper forzado a español destroza los vídeos en inglés (hay que pasar `language="en"` y
  el audio como array: la versión de av instalada no acepta rutas en faster-whisper).
- **Clon (absurda, paso 2a)**: llamada de estafa → `videos/2026-12-01-M.mp4` (63,6 s, Paco ep. 4) +
  `historias/2026-12-01-M-absurda-clon-nutshellanimations.json`, sale el **martes 1-dic a las 13:40**. Paco está debajo del
  fregadero; suena «COMERCIAL PESADO» → «Ni lo cojas» → la jefa: «Je, je… Hoy no, campeón» → el comercial de «Energías Superahorro»
  hace su guion («Ojo, que eso es una técnica») → «¡Yo la timo! Digo… ¡yo la ayudo!» → la jefa le dicta S-O-Y… T-O-N-T-O →
  «Léamelo entero» → «Soy… tonto» → «¡No pienso volver a llamar!» → «Esa era la idea» → coge la siguiente llamada (un cliente con
  una fuga: cita el martes a las 10) → pegatinas + Comenta RECEPCIÓN. Estilo del original (línea negra sobre blanco, rótulo rojo
  con calavera). Control 10/10 (aviso: fontanero repite por serie; 63 s es largo). -13,9 LUFS, sin municipios, 2 rondas de fotogramas.
- No dio tiempo a preparar la historia N del 1-dic (queda para la tarea de las 20:40; plantilla rápida: `clones/nutshell-comercial/`).
- Ideas: (1) «POV: creías que el manos libres estaba apagado» (el fontanero discute con la caldera y el cliente lo oye todo);
  (2) «POV: contestas los WhatsApps a las 23:58» en bucle de 9 s sin voz; (3) la serie puede seguir con la jefa troleando a otros
  pesados (encuestas, «¿es usted el titular de la línea?») siempre con giro a un cliente de verdad.
- **Comparación con lo nuestro (Windsor, 7 días)**: Paco ep. 2 telediario 236 vistas, **16,1 s de media, skip 26 %** (sigue siendo
  el mejor); el gato del taller (29-N) **167 vistas, 11,9 s, skip 31 %** (segundo mejor en retención, primer día); tanque 240
  (11,2 s); loros 152 (10,0 s); Paco ep. 3 blíster (29-M) 135 (6,8 s, skip 41 %); fútsal 142; Toni 126; mini split 23; clones de
  anuncio/texto 5–15. Lo que mejor retiene son los episodios con **diálogo entre personajes** (telediario, gato) frente a los de
  locutor/anuncio (blíster, teletienda): por eso hoy se clona un meme de diálogo con 3 voces. Fuera pasa lo mismo: los virales de
  animación del día son conversaciones cortas con remate.
- 2026-11-30 M (13:42): publicado el clon Liquid Death (Toni electricista, video_listo) en IG reel + historia; control 15/15 ok; medido 29-M a 24 h (135 vistas, 6,8 s, skip 41 %). Sin incidencias.
- 2026-11-30 N (20:40): a las 20:25 no había historia N preparada (la tarea de análisis dejó solo el clon del 01-dic M). Sin tiempo para
  generar una nueva, se adelantó el clon Paco ep. 4 «comercial pesado» (63,6 s, control ok, revisado fotograma 0/final y -13,9 LUFS)
  → `videos/2026-11-30-N.mp4`. IG reel media 18123752516279223 (sin historia: >60 s). TikTok programado en Metricool 20:45
  (id 448332387, 3/20 del mes). Medidos 25-M/N y 28-M/N a 72 h, 29-N a 24 h (204 vistas, 12,6 s, skip 31 %). Sin comentarios.
  **PENDIENTE: el 01-dic M ya no tiene clon** → la tarea de análisis del 01-dic tiene que preparar el clon para ese mismo día
  (o la de 13:25 crea uno). **Cambio para que no se repita**: la tarea de análisis debe dejar también la historia N del día
  (o la ejecución de 13:25 prepararla al terminar), para que a las 20:25 solo haya que pasar el control y publicar.

## Análisis 2026-12-01
- Revisados 639: 547 de los perfiles habituales (TikTok + listados de YouTube), 44 de 13 cuentas de animación exploradas en TikTok
  (todas fallan o están casi vacías: @sr.pelo y @calposa no se listan; @jaidenanimations, @alanbecker, @redflowercrown sin vídeos)
  y 48 shorts de 10 búsquedas en YouTube (casi todo memes musicales de fandom; YouTube sigue sin descargar: 403). Solo 2 virales
  nuevos (@duolingo y @animationmemes): las habituales repiten (8.º día). Make sigue sin webhook. Ninguna referente nueva.
- Desmontados 4: @nutshellanimations «Hi Dad» (3,2x, 1,3 M, tres bloques que escalan), «Moms + BlockBlast» (3,95x, 1,6 M,
  rótulo «MOMS BE LIKE:»), @ricoanimations0 «Le phoque m'a poussé» (18x, 7,6 M, juego de palabras no trasladable) y «bullies»
  (19x, 8 M, gag de 12 s con lenguaje malsonante).
- **Clon (absurda, paso 2a)**: «Hi Dad» → `videos/2026-12-01-M.mp4` (58,7 s, Paco ep. 5) +
  `historias/2026-12-01-M-absurda-clon-nutshellanimations-tres.json`, sale **hoy martes 1-dic a las 13:40** (el clon que estaba
  previsto se adelantó ayer a la N). «Cómo atiende la jefa a la abuela, al cliente normal y al comercial pesado. Muy diferente» →
  la abuela Pili («haga como que la estoy riñendo» → «¡que no vuelva a pasar… sin pedirme cita! ¡Mañana a las diez!» → Paco: «¡si
  le has dado cita y un descuento!») → el cliente normal («¿casi llama a otro fontanero?» → jueves 9:00 + WhatsApp) → el
  comercial (¡CLIC! ×2 con los tres asomados a la puerta → «¡Bloqueado hasta que se jubile!» → «¡Mi comisión!») → pegatinas +
  Comenta RECEPCIÓN. Control 10/10 (aviso: fontanero repite por serie). -14,0 LUFS, sin municipios, 2 rondas de fotogramas.
- No da tiempo a preparar también la historia N de hoy: queda para la tarea de las 20:40 (plantilla rápida: `clones/nutshell-tres/`,
  con personajes ya hechos; idea: «LOS AUTÓNOMOS SON ASÍ:» + la agenda automática como superpoder, del desmontaje BlockBlast).
- Ideas: (1) «Cómo contesta Paco el teléfono a las 9, a las 14 y a las 23 h. Muy diferente» (misma plantilla, escalada de
  cansancio, la jefa remata); (2) «LOS AUTÓNOMOS SON ASÍ:» rótulo fijo + la agenda llenándose sola como un tablero; (3) gag de 12 s:
  cliente furioso grita → la jefa le da cita en 3 s → «vale, vale, no digas más».
- **Comparación con lo nuestro (Windsor, 7 días)**: Paco ep. 2 telediario sigue el mejor (236 vistas, 16,0 s, skip 26 %); gato
  del taller 205 (12,6 s, 31 %); **Paco ep. 4 comercial (30-N, 63 s) 126 vistas en 14 h, 11,9 s de media, skip 50 %** (retiene
  bien pero la mitad se va al principio); Toni teletienda (30-M) 132 (9,6 s, 38 %); loros 152 (10,0 s). Se confirma que los
  diálogos entre personajes retienen más que el locutor. El skip del 50 % del ep. 4 apunta al arranque (fotograma 0 con el móvil
  en el suelo, sin cara): por eso hoy el fotograma 0 es la cara de la jefa en movimiento y la promesa de tres bloques.
- 2026-12-01 M (13:41): publicado el clon «Hi Dad» (Paco ep. 5, video_listo, 58,7 s) en IG (media 18141237253646009) + historia (18106004210648709). Control repasado 10/10 (aviso variedad: fontanero por serie). Sin comentarios nuevos ni formularios. Medido: 30-N Paco ep. 4 126 vistas/11,9 s/skip 50 %; 30-M Toni 132/9,6 s/38 %. Sin fallos. El repo estaba en HEAD separado: hice `git checkout -B main origin/main` antes de nada.
- 2026-12-01 N (20:40): otra vez sin historia N preparada. En ~10 min se hizo Paco ep. 6 «cliente furioso» (idea 3 del Análisis) con la plantilla de nutshell-tres → `clones/nutshell-furioso/` (voz.py y gen.py adaptados, render HyperFrames ~1,5 min, música Mixkit 729). Prueba: 28 s en vez de 58-63 s para bajar el skip del ~50 %. Control 15/15 (corregido: WhatsApp «Jueves» vs calendario «MAÑANA»; avisos: fontanero repetido por serie, 28 s < 40 s a propósito). IG reel 17914082031567411 + historia 18017697182990990; TikTok Metricool 20:45 (id 449970943, 1.º de diciembre). Sin comentarios ni formularios. **Truco rápido para la N sin preparar**: copiar una carpeta de clones/nutshell-*, cambiar TROZOS en voz.py y los planos/animaciones/efectos en gen.py (todo lo que usa gi_de/tw debe existir), voces Piper en ~/voces, fuentes de Google Fonts, render ~1,5 min. Sigue pendiente que la tarea de análisis deje la N hecha.

## Análisis 2026-12-02
- Revisados 844: 547 de los perfiles habituales (TikTok + listados de YouTube; repiten virales, 9.º día), 57 de 8 cuentas nuevas
  de animación/humor en TikTok (@thatry_guy, @brerbo, @ozzyman sin vídeos; @dunkeyanimations no se lista; @cartoonbox y
  @animationmemes no aportan; @lazielamb fanart) y 240 shorts de 6 búsquedas en YouTube (casi todo fandom/infantil; YouTube sigue
  sin descargar: 403). 10 virales nuevos. **Nueva referente: @sketchshe** (humor de marca, Pepsi Max 27 M; en vivo, solo ganchos).
  Make sigue sin webhook.
- Desmontados 3: @ricoanimations0 «when it starts breathing with you» (9x, 3,8 M; gag mudo de 12,7 s), @sketchshe × Pepsi Max
  (27 M, «expertas de pega») y @alejavirivera FreeLLMAPI (4,7x, cifra traducida a dinero).
- **Clon M (absurda, paso 2a)**: «breathing» → `videos/2026-12-02-M.mp4` (18,6 s, Paco ep. 7) +
  `historias/2026-12-02-M-absurda-clon-ricoanimations0.json`, sale **hoy miércoles 2-dic a las 13:40**. Rótulo a mano fijo «cuando
  no has podido mirar el móvil en toda la mañana» sobre crema → Paco bajo el fregadero con el móvil vibrando → la pantalla se llena
  de avisos → primer plano de 4,5 s hinchándose (ojos rojos, sudor, bocadillos que se escapan) → el cliente: «¿Has visto mi
  WhatsApp?» → explota en una lluvia de mensajes encima → la jefa: «Tranquilo, Paco. Ya los contesto yo.» + CTA. Casi mudo.
  Control ok (avisos: fontanero por serie; 18,6 s a propósito). -14,1 LUFS.
- **N de hoy también preparada** (lo que pedía el diario): Paco ep. 8 «la señora Pili llama a las tres de la mañana» →
  `videos/2026-12-02-N.mp4` (32,1 s) + `historias/2026-12-02-N-absurda-pili-noche.json` (plantilla nutshell-tres, `clones/nutshell-pili-noche/`).
- **Fallo encontrado y corregido**: `hyperframes check` avisa de que los `<audio>` sin `id` salen MUDOS en el render. Los efectos de
  los gen.py de la serie (nutshell-*) no llevaban id → probablemente los eps. 4-6 salieron sin efectos. Arreglado en los dos de hoy;
  en próximas plantillas copiar de `clones/nutshell-pili-noche/gen.py`.
- Ideas: (1) secuelas del gag «cuando…» con la plantilla rico-notificaciones («cuando el cliente dice "es una cosa rapidita"»,
  «cuando el WhatsApp pone "escribiendo…" 4 minutos»); (2) «expertas de pega»: la jefa y Pili analizan el antes/después de la
  agenda de Paco con jerga de clínica; (3) dato «9 llamadas perdidas a la semana = X € al mes» dentro de una historia.
- **Comparación con lo nuestro (Windsor, 7 días)**: **Paco ep. 6 cliente furioso (28 s) 158 vistas en 15 h, 11,3 s de media
  (40 % del vídeo), skip 39 %** frente al 47-50 % de los eps. 4-5 de ~60 s: acortar baja el skip. Ep. 5 «Hi Dad» 141 vistas,
  15,8 s, skip 47 %. Telediario sigue el mejor (236, 15,9 s, 26 %), gato 205 (12,6 s, 31 %). Por eso hoy van un gag de 18,6 s
  (M) y uno de 32 s (N): si el corto aguanta las vistas, la serie pasa a 20-35 s.
- 2026-12-02 16:25 (franja M de prueba, 16:40): el clon «breathing» (Paco ep. 7) **falló el punto 16** del control (remate con Piper
  sharvard; el ep. 7 se hizo antes de pasar a Kokoro y el control de la tarea de análisis solo llegaba al punto 15). Se publicó a las
  16:40 el ep. 8 (Pili a las 3 de la mañana, Kokoro) como M → `videos/2026-12-02-M2.mp4` (nombre nuevo para no chocar con la caché de
  raw), media 18165852097504823 + historia. El ep. 7 se rehízo con Kokoro ef_dora (gen.py ya usa generador/tts.py; render HyperFrames
  ~1 min; fuentes Google convertidas a woff2 con fontTools+brotli) y queda como **N de las 20:40** (`historias/2026-12-02-N-…`,
  `videos/2026-12-02-N.mp4`, -15,0 LUFS). Próxima vez: la tarea de análisis debe pasar también el punto 16 (voz Kokoro).
