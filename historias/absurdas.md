# Banco de historias absurdas con giro (lo que mejor funciona — datos del 24/25-nov)

El tanque (Instagram 187 vis., 32 % lo pasa en 3 s; TikTok 648 vis., 9,7 s de media, 18 me gusta, 2 comentarios) y el
fontanero Paco (142 vis.) son los reels que más retienen. Clones "de anuncio" con texto: <3 s de media. Por eso, desde el
25-nov, **cada día sale al menos una historia absurda**.

## Estructura que funciona
1. **Gancho en 1 s**: una situación absurda o un dato real increíble, contado como si fuera noticia o cotilleo
   ("Esto hacían los soldados para que los drones…", "Este puto empanao es el fontanero más…"). Nunca empezar por el negocio.
2. **Escalada**: 2–3 planos que hacen la situación más absurda (sin mencionar todavía nada nuestro).
3. **Giro**: la historia acaba llevando a norte.local / al problema de no coger el teléfono (el QR lleva a nuestra web,
   el fontanero no coge el teléfono, el perro de Hacienda…).
4. **Lo que hacemos** en 1–3 tarjetas (llamadas, WhatsApp, MD de Instagram, agenda) y **CTA**: "Comenta RECEPCIÓN" /
   "Pide tu demo gratis".
5. 20–30 s, voz de Dave + subtítulos en caja, **música de fondo siempre** (ver "Música" en PLAN_DIARIO.md), efectos de
   sonido en cada golpe (ring, whoosh, sello, boing).

## Cómo se hacen
- Dibujo cálido a mano en HyperFrames: copiar `propios/fontanero-empanao/gen.py` (escenas SVG, filtro de lápiz, voz,
  subtítulos, efectos) y cambiar personajes y escenas. Animar siempre un `<g>` interior, nunca el que lleva `transform=`.
- O con extracto literal de un vídeo raro (solo si Hugo lo pasa) + edit nuestro: `propios/extracto-futbol-impacto/gen.py`.
- Humor: gamberro está bien (lo pidió Hugo), pero sin reírse de colectivos reales; el "tonto" es siempre un personaje inventado.

## Ideas (tachar al usarlas; añadir las nuevas que salgan del análisis diario)
- [x] Soldados con códigos QR en el tanque → el QR lleva a norte.local (24-nov)
- [x] Paco, el fontanero más empanao, no coge el teléfono; el perro de Hacienda le fríe a impuestos (23-nov)
- [x] (26-nov) El panadero que contrató 3 loros para coger el teléfono: los loros solo dicen "¿diga?" y "¡ring ring!" → clientes locos → IA
- [ ] La peluquera que contesta WhatsApps con los pies mientras corta el pelo → el cliente acaba con un corte en zigzag → IA
- [x] (27-M, clon de @zachking «a message to all AI») El electricista que se clonó para coger el teléfono: «Este es un mensaje para todas las llamadas perdidas» → 5 Tonis se pelean por el móvil → «mi jefa va a acabar con vosotras» → IA
- [ ] La clínica que pidió a los pacientes que pidieran cita por paloma mensajera → la sala de espera llena de palomas → IA
- [x] (29-N) El taller que puso al gato de recepcionista: el gato tira el móvil de la mesa cada vez que suena → IA
- [ ] El fisio que contesta llamadas en mitad del masaje: el paciente acaba hecho un nudo → IA
- [ ] Dato real: en Japón hubo un hotel atendido por robots dinosaurio → "tu negocio no necesita un dinosaurio, solo esto" → IA
- [ ] Dato real: la primera llamada de teléfono de la historia (Bell, 1876) → 150 años después, tu negocio sigue sin cogerlo → IA
- [ ] El cerrajero que dejó una nota en la puerta "si llamas y no contesto, vuelve en 3 días" → el cliente sigue ahí, con barba → IA
- [ ] La academia cuyo profe contestaba los WhatsApps en clase: los alumnos acaban dando la clase ellos → IA
- [ ] El dentista que contesta el teléfono con el paciente con la boca abierta 40 minutos → IA
- [x] (26-nov, clon 28-M) Mantenimiento preventivo al TELÉFONO de un técnico de aire acondicionado (clon de @soyfranciscorivas)
- [ ] «Acompáñame a…» otra vez: acompáñame a hacerle la ITV al WhatsApp de un taller (luces fundidas = mensajes sin leer) → IA
- [ ] Historia de origen absurda «Hace 9 años me metí en la fontanería… ¡BOOM!… ¡BAM!» de un fontanero inventado (plantilla de @soyfranciscorivas, 13x)
- [ ] «Este es un mensaje para todos los WhatsApps sin leer» (formato N) con una peluquera o un taller; la jefa vuelve como personaje fijo
- [ ] (diciembre) «Empieza la Navidad y estos clientes se ven muy sospechosos»: juguetes de cuerda dibujados avanzando hacia un móvil que nadie coge (de @curiosidadesconmike, 91x)
- [ ] «¿Es real o es IA?»: dos móviles, uno lo coge un humano y otro la recepcionista; el giro es que no se nota (de @zachking, 5,7x)
- [x] (28-nov, clon 29-M de @scrubdaddy 91x) Paco pide un invento desde la antena → «¡Aquí está!»: la recepcionista de bolsillo en blíster (fregadero / escalera / bomberos)
- [ ] Teaser + respuesta en 2 partes: día 1, móvil sonando sin parar sobre una mesa de taller llena de grasa, sin voz, «Ojalá existiera algo para esto 👀»; día 2, el blíster (de @scrubdaddy, 58x)
- [ ] Coro de cumpleaños de la jefa: Paco, el loro, Toni y el vecino cantan una línea cada uno; la jefa llora de emoción (de @duolingo, 18,8x, 12 s)
- [x] (29-nov, clon 30-M de @liquiddeath 6,25x) Teletienda «¿Alguna vez has intentado coger TODAS las llamadas tú solo?»: Toni encadena desgracias (cuadro eléctrico → hueco del ascensor → encerrado → 47 WhatsApps → se hace de noche → el cliente llama a otro electricista… su cuñado) → «¡Tiene que haber una forma mejor!» → «La hay.»
- [ ] «El deporte más extremo del mundo: coger el teléfono con las manos llenas de yeso» (montaje de velada de lucha con rótulos gigantes que cruzan, sin voz; de @liquiddeath 13,6x)
- [ ] «¿Qué es lo peor de estar debajo de un coche? Que no puedes coger el teléfono» + dato inventado «reduce los clientes enfadados un 47 %» (producto absurdo con tono de anuncio elegante; de @liquiddeath urna, 4,2x)

- (30-nov, clon @nutshellanimations) **La jefa y el comercial pesado**: Paco bajo el fregadero, la jefa coge la llamada del comercial de luz y le dicta S-O-Y-T-O-N-T-O; luego da cita a un cliente de verdad. → 01-dic M. Secuelas: encuestador, «¿es usted el titular?», el del seguro del móvil.

- (01-dic, clon @nutshellanimations «Hi Dad») **Cómo atiende la jefa a la abuela, al cliente normal y al comercial pesado**: riña de mentira a la señora Pili que acaba en cita y descuento, cita y WhatsApp al cliente que casi se va a otro, ¡clic! ×2 y bloqueo al comercial. → 01-dic M. Secuelas: «cómo contesta Paco a las 9, a las 14 y a las 23 h»; «la jefa con el cliente que paga, el que regatea y el que nunca paga».

- (02-dic, clon @ricoanimations0 «breathing») **Cuando no has podido mirar el móvil en toda la mañana**: Paco se hincha aguantando
  los avisos y explota en una lluvia de WhatsApps encima del cliente que le pregunta «¿Has visto mi WhatsApp?»; la jefa: «Tranquilo,
  Paco. Ya los contesto yo.» → 02-dic M. Secuelas con la misma plantilla: «cuando el cliente dice "es una cosa rapidita"», «cuando
  te llaman justo al meter la mano en la tubería», «cuando el WhatsApp pone "escribiendo…" 4 minutos».
- [ ] Expertas de pega (de @sketchshe 27 M): la jefa y Pili «analizan el antes y el después» de la agenda de Paco con jerga de
  cirujana estética («hemos hecho un contouring de las 9 a las 14…»).
