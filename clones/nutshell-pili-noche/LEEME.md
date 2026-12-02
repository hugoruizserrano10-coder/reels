Paco ep. 8 (02-dic N): «la señora Pili llama a las tres de la madrugada» con la plantilla de clones/nutshell-tres (estilo del viral
@nutshellanimations «Hi Dad» / «Scam call»: línea negra sobre blanco, rótulo rojo ESPERA AL FINAL… con calavera, un plano por frase).
Solo cambian TROZOS en voz.py y las animaciones/efectos en gen.py (planos ya existentes: rot_pili, seria, pili_pena, pili_guino,
cita, pili_drama, susurro, paco_asoma, lio, paco_asoma2, cta). Los <audio> de efectos llevan id (si no, salen mudos).
Rehacer: carpeta /tmp/pili/p con los assets de clones/rico-notificaciones/LEEME.md; `python3 voz.py /tmp/pili`, copiar voz.wav a
p/assets, `python3 gen.py /tmp/pili`, render (~1,5 min) y loudnorm -14.
