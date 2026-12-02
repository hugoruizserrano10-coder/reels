Paco ep. 7 (02-dic M): clon del gag mudo de @ricoanimations0 «when it starts breathing with you»
(https://www.tiktok.com/@ricoanimations0/video/7693563157494762772 · 3,8 M vistas, 9x su mediana). Desmontaje en
datos/desmontajes/ricoanimations0-7693563157494762772/.
Copiado: fondo crema, rótulo manuscrito fijo arriba (Gochi Hand) «cuando no has podido mirar el móvil en toda la mañana», 5
planos con los tiempos del original (1,7 / 1,4 / 4,5 / 1,3 / 3,9 s), primer plano largo hinchándose con ojos rojos y sudor, la
pregunta que lo dispara y la explosión encima del otro personaje (aquí, una lluvia de bocadillos de WhatsApp/llamadas). Remate
nuestro: la jefa «Tranquilo, Paco. Ya los contesto yo.» + pegatinas + COMENTA RECEPCIÓN.
Rehacer: carpeta /tmp/rico/p con hyperframes.json/meta.json/package.json de clones/zachking-mensaje; assets: ring/boing/logo de
propios/fontanero-empanao/assets, SFX de .claude/skills/media-use/audio/assets/sfx, música Mixkit 729 (assets/musica.mp3) y fuentes
Bangers, Comic Neue 700, Gochi Hand (Google Fonts) + InterDisplay-Black en assets/fonts; voz Piper sharvard en ~/voces.
`python3 gen.py /tmp/rico` (genera voz.wav e index.html; dibujos.py = personajes de la serie) → render (~1 min) → loudnorm -14
y volume -1.6 dB. OJO: los <audio> necesitan id o salen mudos (lo avisa `check`).
