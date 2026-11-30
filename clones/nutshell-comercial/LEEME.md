Clon (30-nov) del viral de @nutshellanimations «Scam call 😳» (https://www.tiktok.com/@nutshellanimations/video/7508023986710711608 ·
2,8 M vistas, 6,9x su mediana) en clave de historia absurda (Paco, ep. 4). Desmontaje en datos/desmontajes/nutshellanimations-7508023986710711608/.
Copiado: rótulo rojo «ESPERA AL FINAL… 💀» arriba + frase en mayúsculas debajo, dibujo a línea negra sobre blanco, un plano por
frase (~1,9 s), bocas que se mueven con la voz; guion: suena → «pone: comercial pesado» → «ni lo cojas» → «hoy no, campeón» →
guion del comercial (y alguien avisa «eso es una técnica») → «¡yo la timo! digo… ¡yo la ayudo!» → dictado letra a letra →
«léamelo entero» → libreta SOYTONTO → «¡no pienso volver a llamar!» → «esa era la idea». Añadido: giro a norte.local (la jefa coge
la siguiente llamada, un cliente con una fuga, y le da cita) + pegatinas y «Comenta RECEPCIÓN».
Rehacer: voces Piper en ~/voces (es_ES-davefx-medium para Paco y es_ES-sharvard-medium, hablante F=jefa, M=comercial, de
huggingface rhasspy/piper-voices); `python3 voz.py /tmp/com`; crear /tmp/com/p con hyperframes.json/meta.json/package.json de
clones/zachking-mensaje y en assets: voz.wav, ring/boing/logo de propios/fontanero-empanao/assets, SFX de
.claude/skills/media-use/audio/assets/sfx (pop, whoosh, impact-bass-1/2, glitch-1, click, chime, sparkle), música Mixkit 738 como
musica.mp3 (a 0,07) y fuentes en assets/fonts (bangers.woff2, comicneue700.woff2, gochihand.woff2, de fonts.gstatic.com);
`python3 gen.py /tmp/com`; render `node .claude/skills/hyperframes/scripts/plugin-cli.mjs render --fps 30 --quality high -o salida.mp4`
(~3 min) y loudnorm a -14. Revisión rápida sin render: `snapshot p --at t1,t2,… --no-end`.
