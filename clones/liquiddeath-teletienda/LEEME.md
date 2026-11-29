Clon (29-nov) del viral de @liquiddeath «Ever tried to source Liquid Death Mountain Water on your own?»
(https://www.tiktok.com/@liquiddeath/video/7636807987838913822 · 4,9 M vistas, 6,25x su mediana) en clave de historia absurda dibujada.
Desmontaje en datos/desmontajes/liquiddeath-7636807987838913822/.
Copiado: pregunta de teletienda «¿Alguna vez has intentado X tú solo?» → cadena de desgracias absurdas, una cada 2–3 s, con su plano
(«pero entonces… y… así que…») → «¡Tiene que haber una forma mejor!» en blanco y negro → «La hay.» con el producto sobre brillo
morado de anuncio → eslogan doble blanco + dorado sobre paisaje nocturno azul. Cambiado: Toni el electricista (personaje del 27-M)
intenta coger todas las llamadas él solo (cuadro eléctrico → hueco del ascensor → encerrado → 47 WhatsApps → se hace de noche →
el cliente llama a otro electricista… que es su cuñado); el producto es la recepcionista con IA (la jefa). Eslogan: «Trabajos
peligrosos. Clientes atendidos.»
Rehacer: `python3 voz.py /tmp/tele` (voz davefx en ~/voces, LS 1,04); crear /tmp/tele/p con hyperframes.json/meta.json/package.json
de clones/zachking-mensaje y en assets: voz.wav, ring/boing/logo de propios/fontanero-empanao/assets, SFX de
.claude/skills/media-use/audio/assets/sfx (whoosh, pop, impact-bass-1/2, riser, sparkle, chime, notification, glitch-1) y
https://assets.mixkit.co/music/322/322.mp3 («Life's a Movie», desde el s 8, 43 s) como musica.mp3; `python3 gen.py /tmp/tele`;
render `node .claude/skills/hyperframes/scripts/plugin-cli.mjs render --fps 30 --quality high -o salida.mp4` (~5,5 min) y loudnorm a -14.
Ojo (aprendido): en SVG, si un <g> tiene transform y GSAP le anima x/y, pierde su posición → envolver en otro <g>. Y dos fromTo sobre
el mismo elemento dejan el «from» del último como estado de reposo (el flash blanco tapaba la escena 1): usar set + to.
