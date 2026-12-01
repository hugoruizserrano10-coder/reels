"""Clon (01-dic) del viral de @nutshellanimations «Hi Dad 😄» (https://www.tiktok.com/@nutshellanimations/video/7534769337006034181,
1,3 M vistas, 3,2x su mediana; anim. Thatry_guy): «Cómo castiga papá al pequeño, al mediano y al mayor. Muy diferente» → tres
bloques que escalan (al pequeño: «haz como que te riño» y la riña se le va de las manos; mamá entra: «¿qué pasa aquí?»; al
mediano, normal; al mayor, sin piedad mientras los otros miran desde la puerta). Aquí (Paco ep. 5): «Cómo atiende la jefa a la
abuela, al cliente normal y al comercial pesado». La abuela Pili: riña de mentira que acaba en cita y descuento (Paco: «¿qué pasa
aquí?»); el cliente normal: «¿casi llama a otro fontanero?» → cita y aviso por WhatsApp; el comercial: ¡CLIC! ×2 con los tres
asomados a la puerta y «¡Bloqueado hasta que se jubile!». Mismo estilo (línea negra sobre blanco, rótulo rojo con calavera y la
frase debajo, un plano por frase, rótulos *CLIC* en gris). Dibujo, guion y voces propios (Piper).
Uso: python3 gen.py carpeta (con voz.json; escribe carpeta/p/index.html)."""
import json, sys, re
BASE = sys.argv[1] if len(sys.argv) > 1 else "/tmp/com"
v = json.load(open(f"{BASE}/voz.json")); T = v["T"]; TR = v["trozos"]; W = v["words"]
K = "#141414"; NAR = "#f07a2a"; AZ = "#5b7fa6"; PIEL = "#f2c39b"
L = f'fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"'
F = f'fill="#fff" stroke="{K}" stroke-width="13" stroke-linejoin="round"'

def bocas(id_, abierta, cerrada):
    return f'<g id="{id_}_ba" opacity="0">{abierta}</g><g id="{id_}_bc">{cerrada}</g>'

# ---------------- la jefa: el móvil con gorra naranja ----------------
def jefa(id_, cara="normal", brazos="abajo"):
    ex, ey = (468, 950), (612, 950)
    def ojo(c, rx=38, ry=48, pr=15, dy=6):
        return f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="{rx}" ry="{ry}" {F} stroke-width="10"/><circle cx="{c[0]+4}" cy="{c[1]+dy}" r="{pr}" fill="{K}"/>'
    cerrado = lambda c: f'<path d="M{c[0]-34} {c[1]+10} Q{c[0]} {c[1]-30} {c[0]+34} {c[1]+10}" {L} stroke-width="11"/>'
    if cara in ("normal", "contesta"):
        ojos = ojo(ex) + ojo(ey); cejas = f'<path d="M428 870 Q468 850 506 866 M574 866 Q612 850 652 870" {L} stroke-width="9"/>'
        ab = f'<path d="M490 1075 Q540 1150 590 1075 Z" fill="{K}"/>'; ce = f'<path d="M495 1085 Q540 1110 585 1085" {L} stroke-width="10"/>'
    elif cara == "picara":
        ojos = (f'<path d="M430 950 A38 40 0 0 0 506 950 Z" {F} stroke-width="10"/><circle cx="476" cy="968" r="13" fill="{K}"/>'
                f'<path d="M574 950 A38 40 0 0 0 650 950 Z" {F} stroke-width="10"/><circle cx="620" cy="968" r="13" fill="{K}"/>')
        cejas = f'<path d="M426 900 L508 925 M572 918 Q612 880 656 896" {L} stroke-width="10"/>'
        ab = f'<path d="M478 1070 Q560 1140 612 1050 Q560 1090 478 1070 Z" fill="{K}"/>'; ce = f'<path d="M478 1075 Q560 1115 612 1050" {L} stroke-width="11"/>'
    elif cara == "seria":
        ojos = (f'<path d="M430 945 A38 40 0 0 0 506 945 Z" {F} stroke-width="10"/><circle cx="470" cy="962" r="13" fill="{K}"/>'
                f'<path d="M574 945 A38 40 0 0 0 650 945 Z" {F} stroke-width="10"/><circle cx="614" cy="962" r="13" fill="{K}"/>')
        cejas = f'<path d="M426 905 L508 918 M572 918 L654 905" {L} stroke-width="10"/>'
        ab = f'<ellipse cx="540" cy="1090" rx="34" ry="16" fill="{K}"/>'; ce = f'<path d="M495 1092 L585 1092" {L} stroke-width="11"/>'
    elif cara == "grita":
        ojos = (f'<path d="M430 935 A38 44 0 0 0 506 935 Z" {F} stroke-width="10"/><circle cx="472" cy="955" r="12" fill="{K}"/>'
                f'<path d="M574 935 A38 44 0 0 0 650 935 Z" {F} stroke-width="10"/><circle cx="610" cy="955" r="12" fill="{K}"/>')
        cejas = f'<path d="M420 870 L510 920 M570 920 L660 870" {L} stroke-width="14"/>'
        ab = f'<path d="M470 1040 Q540 1020 610 1040 Q620 1150 540 1165 Q460 1150 470 1040 Z" fill="{K}"/><path d="M495 1130 Q540 1110 585 1130 Q560 1155 540 1156 Q520 1155 495 1130 Z" fill="#e0262b"/>'
        ce = f'<path d="M480 1060 Q540 1030 600 1060 Q590 1120 540 1125 Q490 1120 480 1060 Z" fill="{K}"/>'
    elif cara == "susto":
        ojos = ojo(ex, 44, 58, 9, -4) + ojo(ey, 44, 58, 9, -4); cejas = f'<path d="M424 860 Q468 830 508 852 M572 852 Q612 830 656 860" {L} stroke-width="9"/>'
        ab = f'<ellipse cx="540" cy="1095" rx="36" ry="48" fill="{K}"/>'; ce = f'<ellipse cx="540" cy="1095" rx="26" ry="30" fill="{K}"/>'
    else:  # alivio / dicta / sonrie: ojos cerrados de felicidad
        ojos = cerrado(ex) + cerrado(ey); cejas = f'<path d="M430 885 Q468 866 506 880 M574 880 Q612 866 650 885" {L} stroke-width="9"/>'
        ab = f'<path d="M478 1060 Q540 1160 602 1060 Z" fill="{K}"/>'
        ce = f'<path d="M482 1066 Q540 1120 598 1066" {L} stroke-width="11"/>' if cara != "dicta" else f'<path d="M490 1066 Q540 1130 590 1066 Z" fill="{K}"/>'
    if brazos == "mejillas":
        br = (f'<path d="M330 1150 Q250 1110 300 1020" {L} stroke-width="14"/><circle cx="306" cy="1004" r="36" {F}/>'
              f'<path d="M750 1150 Q830 1110 780 1020" {L} stroke-width="14"/><circle cx="774" cy="1004" r="36" {F}/>')
    elif brazos == "manos":  # manos juntas (alivio)
        br = (f'<path d="M330 1180 Q300 1300 470 1330" {L} stroke-width="14"/><path d="M750 1180 Q780 1300 610 1330" {L} stroke-width="14"/>'
              f'<ellipse cx="540" cy="1330" rx="80" ry="44" {F}/>')
    elif brazos == "dedo":  # señala hacia arriba (dictando)
        br = (f'<path d="M330 1180 Q240 1250 230 1330" {L} stroke-width="14"/><circle cx="228" cy="1350" r="36" {F}/>'
              f'<path d="M750 1180 Q850 1100 840 980" {L} stroke-width="14"/><circle cx="840" cy="960" r="36" {F}/><path d="M846 930 L852 850" {L} stroke-width="16"/>')
    elif brazos == "susurro":  # mano junto a la boca (cuchicheo)
        br = (f'<path d="M330 1180 Q240 1250 230 1330" {L} stroke-width="14"/><circle cx="228" cy="1350" r="36" {F}/>'
              f'<path d="M750 1200 Q800 1160 690 1090" {L} stroke-width="14"/><ellipse cx="668" cy="1075" rx="34" ry="44" {F}/>')
    elif brazos == "jarra":
        br = (f'<path d="M330 1100 Q230 1180 300 1290 L335 1270" {L} stroke-width="14"/>'
              f'<path d="M750 1100 Q850 1180 780 1290 L745 1270" {L} stroke-width="14"/>')
    else:
        br = (f'<path d="M330 1180 Q240 1250 230 1330" {L} stroke-width="14"/><circle cx="228" cy="1350" r="36" {F}/>'
              f'<path d="M750 1180 Q840 1250 850 1330" {L} stroke-width="14"/><circle cx="852" cy="1350" r="36" {F}/>')
    return f'''<g id="{id_}">
      <path d="M470 1500 L460 1640 M610 1500 L620 1640" {L} stroke-width="14"/>
      <ellipse cx="440" cy="1650" rx="56" ry="24" fill="{K}"/><ellipse cx="640" cy="1650" rx="56" ry="24" fill="{K}"/>
      {br}
      <rect x="330" y="640" width="420" height="870" rx="74" {F} stroke-width="15"/>
      <rect x="368" y="720" width="344" height="700" rx="34" fill="#fff" stroke="{K}" stroke-width="7"/>
      <circle cx="540" cy="684" r="10" fill="{K}"/><rect x="490" y="1450" width="100" height="16" rx="8" fill="{K}"/>
      <path d="M352 680 Q360 520 540 512 Q720 520 728 680 Z" fill="{NAR}" stroke="{K}" stroke-width="13" stroke-linejoin="round"/>
      <path d="M712 660 Q800 650 846 684 Q790 706 712 690 Z" fill="{NAR}" stroke="{K}" stroke-width="11" stroke-linejoin="round"/>
      <circle cx="540" cy="598" r="30" fill="#fff" stroke="{K}" stroke-width="7"/><circle cx="552" cy="590" r="24" fill="{NAR}"/>
      {cejas}{ojos}
      {bocas(id_, ab, ce)}
    </g>'''

# ---------------- el comercial pesado (cascos, bigote) ----------------
def comercial(id_, cara="normal", gris=False):
    piel = "#c8c8c8" if gris else "#fff"
    eL, eR = (462, 880), (618, 880)
    if cara == "normal":
        ojos = "".join(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="40" ry="34" fill="#fff" stroke="{K}" stroke-width="10"/><path d="M{c[0]-40} {c[1]-4} L{c[0]+40} {c[1]-4}" {L} stroke-width="12"/><circle cx="{c[0]+6}" cy="{c[1]+14}" r="12" fill="{K}"/>' for c in (eL, eR))
        cejas = f'<path d="M418 830 Q462 812 504 828 M576 828 Q618 812 662 830" {L} stroke-width="10"/>'
    elif cara == "ojos":
        ojos = "".join(f'<path d="M{c[0]-38} {c[1]} Q{c[0]} {c[1]+34} {c[0]+38} {c[1]}" {L} stroke-width="11"/>' for c in (eL, eR))
        cejas = f'<path d="M418 820 Q462 798 504 816 M576 816 Q618 798 662 820" {L} stroke-width="10"/>'
    elif cara == "heroe":
        ojos = "".join(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="34" ry="40" fill="#fff" stroke="{K}" stroke-width="10"/><circle cx="{c[0]}" cy="{c[1]}" r="14" fill="{K}"/>' for c in (eL, eR))
        cejas = f'<path d="M418 820 L504 845 M576 845 L662 820" {L} stroke-width="13"/>'
    elif cara == "confuso":
        ojos = (f'<ellipse cx="{eL[0]}" cy="{eL[1]}" rx="48" ry="56" fill="#fff" stroke="{K}" stroke-width="10"/><circle cx="{eL[0]}" cy="{eL[1]}" r="10" fill="{K}"/>'
                f'<ellipse cx="{eR[0]}" cy="{eR[1]+6}" rx="28" ry="26" fill="#fff" stroke="{K}" stroke-width="10"/><circle cx="{eR[0]}" cy="{eR[1]+8}" r="9" fill="{K}"/>')
        cejas = f'<path d="M408 790 Q462 760 510 790 M580 850 L656 846" {L} stroke-width="10"/>'
    elif cara == "abajo":
        ojos = "".join(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="38" ry="34" fill="#fff" stroke="{K}" stroke-width="10"/><circle cx="{c[0]+4}" cy="{c[1]+20}" r="12" fill="{K}"/>' for c in (eL, eR))
        cejas = f'<path d="M418 834 Q462 820 504 834 M576 834 Q618 820 662 834" {L} stroke-width="10"/>'
    else:  # enfado
        ojos = "".join(f'<ellipse cx="{c[0]}" cy="{c[1]+6}" rx="40" ry="38" fill="#fff" stroke="{K}" stroke-width="10"/><circle cx="{c[0]+(10 if c==eL else -10)}" cy="{c[1]+10}" r="11" fill="{K}"/>' for c in (eL, eR))
        cejas = f'<path d="M410 812 L510 866 M570 866 L670 812" {L} stroke-width="15"/>'
    if cara == "enfado":
        ab = f'<rect x="490" y="1040" width="100" height="44" rx="10" fill="#fff" stroke="{K}" stroke-width="9"/><path d="M490 1062 L590 1062 M515 1040 L515 1084 M540 1040 L540 1084 M565 1040 L565 1084" {L} stroke-width="5"/>'
        ce = f'<path d="M495 1066 Q540 1046 585 1066" {L} stroke-width="11"/>'
    elif cara == "heroe":
        ab = f'<path d="M478 1040 Q540 1120 602 1040 Z" fill="{K}"/>'; ce = f'<path d="M482 1046 Q540 1090 598 1046" {L} stroke-width="11"/>'
    else:
        ab = f'<ellipse cx="540" cy="1058" rx="32" ry="24" fill="{K}"/>'; ce = f'<path d="M505 1058 Q540 1068 575 1058" {L} stroke-width="10"/>'
    brazos = ""
    if cara == "ojos":  # mano abierta explicando
        brazos = (f'<path d="M760 1400 Q860 1330 860 1220" {L} stroke-width="16"/><circle cx="866" cy="1196" r="46" fill="{piel}" stroke="{K}" stroke-width="11"/>'
                  f'<path d="M840 1160 L826 1110 M866 1152 L866 1098 M892 1160 L906 1112 M908 1196 L950 1180" {L} stroke-width="11"/>')
    elif cara == "heroe":  # puño en alto
        brazos = f'<path d="M780 1420 Q900 1250 930 1060" {L} stroke-width="16"/><circle cx="935" cy="1010" r="58" fill="{piel}" stroke="{K}" stroke-width="12"/><path d="M897 990 L973 990 M897 1020 L973 1020" {L} stroke-width="7"/>'
    elif cara == "enfado":  # manos arriba
        brazos = (f'<path d="M300 1420 Q200 1200 210 820" {L} stroke-width="16"/><circle cx="210" cy="790" r="50" fill="{piel}" stroke="{K}" stroke-width="11"/>'
                  f'<path d="M780 1420 Q880 1200 870 820" {L} stroke-width="16"/><circle cx="870" cy="790" r="50" fill="{piel}" stroke="{K}" stroke-width="11"/>')
    elif cara == "abajo":  # libreta y boli
        brazos = (f'<g transform="rotate(-12 600 1420)"><rect x="430" y="1310" width="340" height="250" rx="14" {F}/>'
                  f'<path d="M470 1300 L470 1330 M520 1300 L520 1330 M570 1300 L570 1330 M620 1300 L620 1330 M670 1300 L670 1330 M720 1300 L720 1330" {L} stroke-width="9"/>'
                  f'<text x="470" y="1430" font-family="Gochi Hand" font-size="64" fill="{K}">SOYTON…</text></g>'
                  f'<path d="M800 1560 L700 1420" stroke="{K}" stroke-width="18" stroke-linecap="round"/><circle cx="800" cy="1500" r="44" fill="{piel}" stroke="{K}" stroke-width="11"/>')
    preg = f'<text x="800" y="760" font-family="Bangers" font-size="220" fill="{K}">?</text>' if cara == "confuso" else ""
    return f'''<g id="{id_}">
      <path d="M180 1920 Q200 1330 540 1250 Q880 1330 900 1920 Z" fill="#fff" stroke="{K}" stroke-width="14"/>
      <path d="M470 1150 L470 1260 M610 1150 L610 1260" {L} stroke-width="13"/>
      <path d="M455 1262 L540 1330 L625 1262" {L} stroke-width="12"/><path d="M520 1330 L500 1560 L540 1610 L580 1560 L560 1330 Z" fill="{K}"/>
      {brazos}
      <circle cx="540" cy="900" r="250" fill="{piel}" stroke="{K}" stroke-width="14"/>
      <path d="M296 860 Q280 640 540 628 Q800 640 784 860 Q745 750 660 738 Q560 800 420 742 Q332 770 296 860 Z" fill="{K}"/>
      <path d="M282 900 Q285 595 540 590 Q795 595 798 900" fill="none" stroke="{K}" stroke-width="24"/>
      <rect x="244" y="820" width="78" height="160" rx="34" fill="{K}"/><rect x="758" y="820" width="78" height="160" rx="34" fill="{K}"/>
      <path d="M300 960 Q320 1090 440 1100" {L} stroke-width="12"/><ellipse cx="452" cy="1100" rx="24" ry="18" fill="{K}"/>
      {cejas}{ojos}
      <path d="M432 1010 Q470 952 540 985 Q610 952 648 1010 Q600 1032 540 1006 Q480 1032 432 1010 Z" fill="{K}"/>
      {bocas(id_, ab, ce)}
      {preg}
    </g>'''

# ---------------- Paco y la cocina ----------------
def cocina(id_, piernas=True, movil=True):
    p = ""
    if piernas:
        p = f'''<g id="{id_}pier"><path d="M430 1440 L380 1760 L470 1770 L505 1440 Z M560 1440 L600 1770 L690 1760 L640 1440 Z" fill="{AZ}" stroke="{K}" stroke-width="12" stroke-linejoin="round"/>
        <path d="M350 1760 Q350 1730 380 1730 L475 1730 Q495 1770 470 1800 L360 1800 Q340 1790 350 1760 Z M595 1730 L690 1730 Q720 1730 720 1760 Q730 1790 710 1800 L600 1800 Q575 1770 595 1730 Z" fill="{K}"/></g>'''
    m = ""
    if movil:
        m = f'<g id="{id_}mov"><g transform="translate(666 1095) scale(0.36)">{jefa(id_+"j", "susto")}</g></g>' \
            f'<g id="{id_}zz"><path d="M690 1400 L655 1370 L690 1340 L655 1310 M1000 1400 L1035 1370 L1000 1340 L1035 1310" {L} stroke-width="9"/></g>'
    return f'''<g id="{id_}">
      <path d="M0 1720 L1080 1720" {L} stroke-width="10"/>
      <path d="M100 760 L980 760 L980 820 L100 820 Z" {F}/>
      <path d="M380 760 Q380 640 470 640 Q560 640 560 700" {L} stroke-width="16"/><path d="M540 700 L580 700" {L} stroke-width="16"/>
      <rect x="140" y="820" width="800" height="640" {F}/>
      <rect x="250" y="870" width="580" height="560" fill="#e9e9e9" stroke="{K}" stroke-width="10"/>
      <path d="M470 870 L470 1040 Q470 1100 540 1100 L600 1100 L600 1180 M600 1180 L680 1180" {L} stroke-width="18"/>
      <path d="M140 820 L40 760 L40 1540 L140 1460 Z" {F}/><path d="M940 820 L1040 760 L1040 1540 L940 1460 Z" {F}/>
      <circle cx="110" cy="1140" r="12" fill="{K}"/><circle cx="970" cy="1140" r="12" fill="{K}"/>
      {p}{m}
    </g>'''

def paco_asoma(id_, cara="seria"):
    ojos = (f'<path d="M455 1180 A30 30 0 0 0 515 1180 Z" fill="#fff" stroke="{K}" stroke-width="9"/><circle cx="488" cy="1192" r="10" fill="{K}"/>'
            f'<path d="M560 1180 A30 30 0 0 0 620 1180 Z" fill="#fff" stroke="{K}" stroke-width="9"/><circle cx="592" cy="1192" r="10" fill="{K}"/>'
            f'<path d="M446 1140 L520 1160 M556 1160 L630 1140" {L} stroke-width="10"/>') if cara == "seria" else \
           (f'<ellipse cx="485" cy="1180" rx="32" ry="38" fill="#fff" stroke="{K}" stroke-width="9"/><circle cx="500" cy="1186" r="11" fill="{K}"/>'
            f'<ellipse cx="595" cy="1180" rx="22" ry="26" fill="#fff" stroke="{K}" stroke-width="9"/><circle cx="606" cy="1184" r="9" fill="{K}"/>'
            f'<path d="M446 1120 Q485 1100 520 1124 M565 1150 L630 1148" {L} stroke-width="10"/>')
    ab = f'<ellipse cx="540" cy="1310" rx="30" ry="22" fill="{K}"/>'; ce = f'<path d="M510 1312 L570 1312" {L} stroke-width="10"/>'
    return f'''<g id="{id_}">
      <path d="M0 1500 L1080 1500" {L} stroke-width="10"/>
      <rect x="-20" y="380" width="1120" height="1120" fill="#e9e9e9" stroke="{K}" stroke-width="12"/>
      <path d="M300 380 L300 620 Q300 700 400 700 L560 700" {L} stroke-width="22"/>
      <path d="M760 1500 Q760 1400 860 1380 L1080 1380" fill="{AZ}" stroke="{K}" stroke-width="12"/>
      <ellipse cx="540" cy="1230" rx="200" ry="190" fill="{PIEL}" stroke="{K}" stroke-width="13"/>
      <path d="M340 1170 Q345 1010 540 1004 Q735 1010 740 1170 Z" fill="#e8692e" stroke="{K}" stroke-width="13" stroke-linejoin="round"/>
      <path d="M720 1150 Q820 1146 850 1180 Q800 1198 724 1188 Z" fill="#e8692e" stroke="{K}" stroke-width="11"/>
      {ojos}
      <path d="M440 1270 Q490 1236 540 1262 Q590 1236 640 1270 Q620 1300 540 1282 Q460 1300 440 1270 Z" fill="#6b4a33" stroke="{K}" stroke-width="8"/>
      {bocas(id_, ab, ce)}
      <path d="M230 1500 Q200 1440 250 1400" {L} stroke-width="14"/><circle cx="255" cy="1390" r="34" fill="{PIEL}" stroke="{K}" stroke-width="10"/>
      <path d="M250 1370 L190 1260 M175 1240 Q195 1225 210 1245 Q218 1262 198 1272" stroke="#8a8f96" stroke-width="18" stroke-linecap="round" fill="none"/>
    </g>'''


LILA = "#b9a3d9"; VERDE = "#8cc08f"; PELO = "#6b4a33"; CANA = "#ececec"
def ring(id_, x=860, y=760):  # ondas de «está sonando»
    return f'<g id="{id_}"><path d="M{x} {y-60} Q{x+50} {y} {x} {y+60} M{x+45} {y-100} Q{x+115} {y} {x+45} {y+100}" {L} stroke-width="11"/></g>'

# ---------------- la abuela Pili (moño, gafas, rebeca lila, teléfono fijo) ----------------
def pili(id_, cara="normal", telefono=True):
    gx = (455, 625); gy = 905
    cej0 = f'<path d="M405 815 Q455 795 500 812 M580 812 Q625 795 675 815" {L} stroke-width="9"/>'
    if cara == "normal":
        ojos = "".join(f'<circle cx="{x}" cy="{gy+6}" r="13" fill="{K}"/>' for x in gx); cejas = cej0
    elif cara == "pena":
        ojos = "".join(f'<circle cx="{x}" cy="{gy+4}" r="30" fill="#fff" stroke="{K}" stroke-width="8"/><circle cx="{x}" cy="{gy+12}" r="18" fill="{K}"/><circle cx="{x+6}" cy="{gy+4}" r="6" fill="#fff"/>' for x in gx)
        ojos += f'<path d="M412 960 Q400 1010 420 1030 Q440 1010 412 960 Z" fill="#7fb7e8" stroke="{K}" stroke-width="5"/>'
        cejas = f'<path d="M410 830 Q455 800 500 790 M580 790 Q625 800 670 830" {L} stroke-width="9"/>'
    elif cara == "guino":
        ojos = f'<path d="M425 {gy+8} Q455 {gy-14} 485 {gy+8}" {L} stroke-width="10"/><circle cx="{gx[1]}" cy="{gy+6}" r="14" fill="{K}"/>'
        cejas = f'<path d="M405 840 Q455 830 500 845 M580 800 Q625 780 675 805" {L} stroke-width="9"/>'
    elif cara == "drama":
        ojos = (f'<path d="M425 {gy-15} L485 {gy+5} L425 {gy+25} M655 {gy-15} L595 {gy+5} L655 {gy+25}" {L} stroke-width="10"/>'
                f'<path d="M385 960 Q350 1060 375 1150 M695 960 Q730 1060 705 1150" stroke="#7fb7e8" stroke-width="22" stroke-linecap="round" fill="none"/>')
        cejas = f'<path d="M405 845 Q455 800 500 805 M580 805 Q625 800 675 845" {L} stroke-width="9"/>'
    elif cara == "susto":
        ojos = "".join(f'<circle cx="{x}" cy="{gy}" r="34" fill="#fff" stroke="{K}" stroke-width="8"/><circle cx="{x}" cy="{gy}" r="8" fill="{K}"/>' for x in gx)
        cejas = f'<path d="M405 800 Q455 770 500 790 M580 790 Q625 770 675 800" {L} stroke-width="9"/>'
    else:  # feliz
        ojos = "".join(f'<path d="M{x-30} {gy+12} Q{x} {gy-20} {x+30} {gy+12}" {L} stroke-width="10"/>' for x in gx); cejas = cej0
    if cara in ("drama", "susto"):
        ab = f'<ellipse cx="540" cy="1060" rx="44" ry="52" fill="{K}"/>'; ce = f'<ellipse cx="540" cy="1062" rx="34" ry="36" fill="{K}"/>'
    elif cara == "pena":
        ab = f'<ellipse cx="540" cy="1060" rx="26" ry="22" fill="{K}"/>'; ce = f'<path d="M500 1072 Q540 1040 580 1072" {L} stroke-width="10"/>'
    else:
        ab = f'<path d="M488 1040 Q540 1110 592 1040 Z" fill="{K}"/>'; ce = f'<path d="M490 1046 Q540 1086 590 1046" {L} stroke-width="10"/>'
    tel = ""
    if telefono:
        tel = (f'<path d="M870 1100 Q960 1200 900 1350 Q840 1420 900 1500" fill="none" stroke="{K}" stroke-width="7" stroke-dasharray="2 16" stroke-linecap="round"/>'
               f'<g transform="translate(75 70) rotate(-22 770 920)"><path d="M740 760 Q700 760 700 800 L700 1050 Q700 1090 740 1090 L800 1090 Q830 1090 830 1060 L830 1030 L780 1030 L780 820 L830 820 L830 790 Q830 760 800 760 Z" fill="#d1473f" stroke="{K}" stroke-width="11" stroke-linejoin="round"/></g>'
               f'<path d="M790 1420 Q920 1320 890 1160" {L} stroke-width="15"/><circle cx="890" cy="1150" r="40" fill="{PIEL}" stroke="{K}" stroke-width="10"/>')
    return (f'<g id="{id_}">'
      f'<path d="M200 1920 Q210 1300 540 1240 Q870 1300 880 1920 Z" fill="{LILA}" stroke="{K}" stroke-width="14"/>'
      f'<path d="M540 1250 L540 1920" {L} stroke-width="9"/><circle cx="560" cy="1420" r="12" fill="#fff" stroke="{K}" stroke-width="5"/><circle cx="560" cy="1560" r="12" fill="#fff" stroke="{K}" stroke-width="5"/>'
      f'<circle cx="540" cy="590" r="92" fill="{CANA}" stroke="{K}" stroke-width="12"/>'
      f'<circle cx="540" cy="910" r="235" fill="{PIEL}" stroke="{K}" stroke-width="14"/>'
      f'<path d="M300 900 Q290 660 540 655 Q790 660 780 900 Q760 780 700 760 Q620 720 540 760 Q460 720 380 760 Q320 780 300 900 Z" fill="{CANA}" stroke="{K}" stroke-width="12" stroke-linejoin="round"/>'
      f'<circle cx="310" cy="980" r="14" fill="#fff" stroke="{K}" stroke-width="6"/>'
      f'<circle cx="{gx[0]}" cy="{gy}" r="64" fill="#fff" fill-opacity="0.35" stroke="{K}" stroke-width="10"/><circle cx="{gx[1]}" cy="{gy}" r="64" fill="#fff" fill-opacity="0.35" stroke="{K}" stroke-width="10"/>'
      f'<path d="M519 {gy-6} Q540 {gy-22} 561 {gy-6}" {L} stroke-width="9"/>'
      f'{cejas}{ojos}'
      f'<path d="M380 1020 Q400 1035 420 1020 M660 1020 Q680 1035 700 1020" stroke="#e89a9a" stroke-width="14" stroke-linecap="round" fill="none"/>'
      f'{bocas(id_, ab, ce)}{tel}</g>')

# ---------------- el cliente normal (pelo corto, camisa verde, móvil) ----------------
def cliente(id_, cara="normal"):
    eL, eR = (465, 900), (615, 900)
    if cara == "pena":
        ojos = "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="36" fill="#fff" stroke="{K}" stroke-width="9"/><circle cx="{x}" cy="{y+10}" r="14" fill="{K}"/>' for x, y in (eL, eR))
        cejas = f'<path d="M420 845 Q465 820 505 805 M575 805 Q615 820 660 845" {L} stroke-width="10"/>'
        ab = f'<ellipse cx="540" cy="1060" rx="28" ry="22" fill="{K}"/>'; ce = f'<path d="M500 1075 Q540 1045 580 1075" {L} stroke-width="10"/>'
    elif cara == "susto":
        ojos = "".join(f'<circle cx="{x}" cy="{y}" r="40" fill="#fff" stroke="{K}" stroke-width="9"/><circle cx="{x}" cy="{y}" r="9" fill="{K}"/>' for x, y in (eL, eR))
        ojos += f'<path d="M700 790 Q690 830 705 845 Q722 830 700 790 Z" fill="#7fb7e8" stroke="{K}" stroke-width="5"/>'
        cejas = f'<path d="M420 820 Q465 790 505 808 M575 808 Q615 790 660 820" {L} stroke-width="10"/>'
        ab = f'<path d="M470 1040 Q540 1010 610 1040 L600 1080 Q540 1100 480 1080 Z" fill="#fff" stroke="{K}" stroke-width="9"/><path d="M480 1060 L600 1060" {L} stroke-width="5"/>'
        ce = f'<path d="M470 1050 Q505 1030 540 1050 Q575 1070 610 1050" {L} stroke-width="10"/>'
    elif cara == "feliz":
        ojos = "".join(f'<path d="M{x-30} {y+10} Q{x} {y-22} {x+30} {y+10}" {L} stroke-width="11"/>' for x, y in (eL, eR))
        cejas = f'<path d="M425 835 Q465 818 505 832 M575 832 Q615 818 655 835" {L} stroke-width="10"/>'
        ab = f'<path d="M480 1030 Q540 1120 600 1030 Z" fill="{K}"/>'; ce = ab
    else:
        ojos = "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="{K}"/>' for x, y in (eL, eR))
        cejas = f'<path d="M425 845 Q465 828 505 842 M575 842 Q615 828 655 845" {L} stroke-width="10"/>'
        ab = f'<path d="M485 1035 Q540 1100 595 1035 Z" fill="{K}"/>'; ce = f'<path d="M490 1042 Q540 1078 590 1042" {L} stroke-width="10"/>'
    return (f'<g id="{id_}">'
      f'<path d="M190 1920 Q200 1310 540 1250 Q880 1310 890 1920 Z" fill="{VERDE}" stroke="{K}" stroke-width="14"/>'
      f'<path d="M455 1262 L540 1350 L625 1262" fill="#fff" stroke="{K}" stroke-width="12" stroke-linejoin="round"/>'
      f'<circle cx="540" cy="910" r="235" fill="{PIEL}" stroke="{K}" stroke-width="14"/>'
      f'<path d="M305 880 Q300 660 540 655 Q780 660 775 880 Q750 760 690 745 L640 790 L600 735 L540 790 L480 735 L430 790 L390 745 Q330 760 305 880 Z" fill="{PELO}" stroke="{K}" stroke-width="12" stroke-linejoin="round"/>'
      f'{cejas}{ojos}{bocas(id_, ab, ce)}'
      f'<path d="M760 1500 Q880 1300 800 1080" {L} stroke-width="15"/>'
      f'<rect x="760" y="830" width="80" height="170" rx="16" fill="{K}" transform="rotate(14 800 915)"/><circle cx="800" cy="1060" r="42" fill="{PIEL}" stroke="{K}" stroke-width="10"/>'
      f'</g>')

# ---------------- cabezas que se asoman a la puerta (Paco, Pili, cliente) ----------------
def paco_cabeza(cara):
    if cara == "susto":
        ojos = (f'<ellipse cx="485" cy="1180" rx="32" ry="38" fill="#fff" stroke="{K}" stroke-width="9"/><circle cx="485" cy="1180" r="9" fill="{K}"/>'
                f'<ellipse cx="595" cy="1180" rx="32" ry="38" fill="#fff" stroke="{K}" stroke-width="9"/><circle cx="595" cy="1180" r="9" fill="{K}"/>')
        boca = f'<ellipse cx="540" cy="1330" rx="30" ry="34" fill="{K}"/>'
    else:  # feliz
        ojos = f'<path d="M455 1190 Q485 1160 515 1190 M565 1190 Q595 1160 625 1190" {L} stroke-width="10"/>'
        boca = f'<path d="M490 1300 Q540 1370 590 1300 Z" fill="{K}"/>'
    return (f'<ellipse cx="540" cy="1230" rx="200" ry="190" fill="{PIEL}" stroke="{K}" stroke-width="13"/>'
      f'<path d="M340 1170 Q345 1010 540 1004 Q735 1010 740 1170 Z" fill="#e8692e" stroke="{K}" stroke-width="13" stroke-linejoin="round"/>'
      f'<path d="M720 1150 Q820 1146 850 1180 Q800 1198 724 1188 Z" fill="#e8692e" stroke="{K}" stroke-width="11"/>'
      f'{ojos}{boca}'
      f'<path d="M440 1270 Q490 1236 540 1262 Q590 1236 640 1270 Q620 1300 540 1282 Q460 1300 440 1270 Z" fill="#6b4a33" stroke="{K}" stroke-width="8"/>')

def puerta(id_, caras=("susto", "susto", "susto")):
    cp, cpi, ccl = caras
    def cab(sv, cx, cy, s, n):
        return (f'<clipPath id="{id_}c{n}"><circle cx="540" cy="900" r="300"/></clipPath>'
                f'<g transform="translate({cx} {cy}) scale({s}) translate(-540 -900)"><g clip-path="url(#{id_}c{n})">{sv}</g></g>')
    pi = pili(id_ + "pi", cpi, telefono=False); cl = cliente(id_ + "cl", ccl)
    pc = f'<g transform="translate(0 -330)">{paco_cabeza(cp)}</g>'
    return (f'<g id="{id_}">'
      f'<g id="{id_}h0">{cab(pc, 560, 660, 0.62, 0)}</g>'
      f'<g id="{id_}h1">{cab(pi, 560, 1060, 0.62, 1)}</g>'
      f'<g id="{id_}h2">{cab(cl, 560, 1460, 0.62, 2)}</g>'
      f'<rect x="700" y="330" width="420" height="1700" fill="#e9e9e9" stroke="{K}" stroke-width="14"/>'
      f'<path d="M700 330 L700 1920" stroke="#bdbdbd" stroke-width="30"/>'
      f'<path d="M-20 1800 L700 1800" {L} stroke-width="10"/>'
      f'</g>')

def calendario(id_, dia="MAÑANA", hora="10:00", x=700, y=420):
    return (f'<g id="{id_}"><rect x="{x}" y="{y}" width="320" height="270" rx="26" {F}/><rect x="{x}" y="{y}" width="320" height="80" rx="26" fill="#e0262b" stroke="{K}" stroke-width="13"/>'
      f'<text x="{x+160}" y="{y+65}" text-anchor="middle" font-family="Bangers" font-size="52" fill="#fff">{dia}</text>'
      f'<text x="{x+160}" y="{y+220}" text-anchor="middle" font-family="Bangers" font-size="120" fill="{K}">{hora}</text>'
      f'<circle cx="{x+300}" cy="{y+260}" r="56" fill="#2e9e57" stroke="{K}" stroke-width="10"/><path d="M{x+270} {y+260} L{x+293} {y+283} L{x+330} {y+240}" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round"/></g>')

def wasap(id_, x=60, y=1560):
    return (f'<g id="{id_}"><rect x="{x}" y="{y}" width="600" height="200" rx="30" fill="#dcf8c6" stroke="{K}" stroke-width="11"/>'
      f'<path d="M{x+40} {y+200} L{x+20} {y+250} L{x+90} {y+200} Z" fill="#dcf8c6" stroke="{K}" stroke-width="9" stroke-linejoin="round"/>'
      f'<text x="{x+34}" y="{y+72}" font-family="Comic Neue" font-weight="700" font-size="46" fill="#128c4a">WhatsApp · Recordatorio</text>'
      f'<text x="{x+34}" y="{y+146}" font-family="Comic Neue" font-weight="700" font-size="52" fill="{K}">Jueves 9:00 · Paco</text>'
      f'<text x="{x+520}" y="{y+182}" font-family="Comic Neue" font-weight="700" font-size="36" fill="#34b7f1">✓✓</text></g>')

def clic(id_):
    return (f'<g id="{id_}"><circle cx="540" cy="1020" r="230" fill="#e0262b" stroke="{K}" stroke-width="16"/>'
      f'<g transform="rotate(135 540 1020)"><path d="M400 1050 Q540 920 680 1050 L668 1120 L596 1106 L590 1060 Q540 1040 490 1060 L484 1106 L412 1120 Z" fill="#fff" stroke="{K}" stroke-width="10" stroke-linejoin="round"/></g>'
      f'<text x="540" y="1530" text-anchor="middle" font-family="Bangers" font-size="230" fill="{K}" letter-spacing="8">¡CLIC!</text></g>')

def esc(sv, s=1.0, o="540 1000"):
    if s == 1.0: return sv
    x, y = o.split()
    return f'<g transform="translate({x} {y}) scale({s}) translate(-{x} -{y})">{sv}</g>'

def mini(sv, cx, cy, s, sid):
    return f'<g transform="translate({cx} {cy}) scale({s}) translate(-540 -1000)"><g id="{sid}">{sv}</g></g>'

# ---------------- planos: uno por trozo de voz ----------------
def plano(pl, i):
    pid = f"p{i}"; f = pid + "f"
    C = lambda sv: f'<g id="{pid}cam">{sv}</g>'
    if pl == "intro":       return C(esc(jefa(f, "seria", "jarra"), 1.25)), [f]
    if pl in ("intro_tres", "intro_tres2"):
        j = f'<g transform="translate(540 790) scale(0.52) translate(-540 -1000)">{jefa(f, "seria", "jarra")}</g>'
        fila = mini(pili(pid + "pa", "feliz"), 215, 1480, 0.34, pid + "a") + mini(cliente(pid + "cb", "normal"), 540, 1480, 0.34, pid + "b") + mini(comercial(pid + "cc", "normal"), 865, 1480, 0.34, pid + "c")
        return C(j + fila + f'<rect x="-20" y="1650" width="1120" height="400" fill="#fff"/><path d="M30 1650 L1050 1650" {L} stroke-width="9"/>'), [f]
    if pl == "rot_pili":    return C(esc(pili(f, "feliz"), 0.85, "540 1150") + ring(pid + "r", 900, 820)), [f]
    if pl == "rot_cli":     return C(esc(cliente(f, "normal"), 0.85, "540 1150") + ring(pid + "r", 900, 820)), [f]
    if pl == "rot_com":     return C(esc(comercial(f, "normal"), 0.85, "540 1150") + ring(pid + "r", 930, 760)), [f]
    if pl == "pili":        return C(pili(f, "normal")), [f]
    if pl == "pili_pena":   return C(esc(pili(f, "pena"), 1.3, "540 950")), [f]
    if pl == "pili_guino":  return C(pili(f, "guino")), [f]
    if pl == "pili_drama":  return C(esc(pili(f, "drama"), 1.2, "540 950")), [f]
    if pl in ("seria", "seria2"): return C(esc(jefa(f, "seria", "jarra"), 1.4)), [f]
    if pl == "susurro":     return C(esc(jefa(f, "picara", "susurro"), 1.3)), [f]
    if pl == "grita":       return C(jefa(f, "grita", "jarra")) + calendario(pid + "cal", "MAÑANA", "10:00"), [f]
    if pl == "grita2":      return C(jefa(f, "grita", "jarra")) + calendario(pid + "cal", "JUEVES", "9:00") + wasap(pid + "wa"), [f]
    if pl == "grita_cerca": return C(esc(jefa(f, "grita", "jarra"), 1.7, "540 1000")), [f]
    if pl == "lio":         return C(jefa(f, "sonrie", "mejillas")), [f]
    if pl == "paco_asoma":  return C(paco_asoma(f, "seria")), [f]
    if pl == "paco_asoma2": return C(paco_asoma(f, "duda")), [f]
    if pl == "cli":         return C(cliente(f, "normal")), [f]
    if pl == "cli_pena":    return C(esc(cliente(f, "pena"), 1.3, "540 950")), [f]
    if pl == "cli_ok":      return C(cliente(f, "susto")), [f]
    if pl == "com":         return C(comercial(f, "normal")), [f]
    if pl == "com_ojos":    return C(comercial(f, "ojos")), [f]
    if pl == "com_heroe":   return C(comercial(f, "heroe")), [f]
    if pl == "com_enfado":  return C(comercial(f, "enfado", gris=True)), [f]
    if pl == "cuelga":      return C(clic(pid + "clic")), []
    if pl == "puerta":      return C(puerta(pid + "pu", ("susto", "susto", "susto"))), []
    if pl == "puerta2":     return C(puerta(pid + "pu", ("feliz", "susto", "susto"))), []
    if pl == "puerta3":     return C(puerta(pid + "pu", ("feliz", "feliz", "feliz"))), []
    if pl == "cta":         return f'<g id="{pid}cam" transform="translate(540 1300) scale(0.78) translate(-540 -1100)">{jefa(f, "sonrie", "abajo")}</g>', [f]
    raise ValueError(pl)

# agrupar trozos consecutivos del mismo plano «cta» en un solo clip
grupos = []
for tr in TR:
    if grupos and tr["plano"] == "cta" and grupos[-1][0]["plano"] == "cta": grupos[-1].append(tr)
    else: grupos.append([tr])
cortes = [0.0] + [g[0]["t0"] - 0.06 for g in grupos[1:]] + [T]
clips, js = [], []
J = js.append
bocas_de = {}
for gi, g in enumerate(grupos):
    a, b = cortes[gi], cortes[gi + 1]
    svg, quien = plano(g[0]["plano"], gi)
    extra = ""
    if g[0]["plano"] == "cta":
        extra = '''<div class="pegs"><div id="pg0" class="peg">LLAMADAS ✓</div><div id="pg1" class="peg">WHATSAPP ✓</div><div id="pg2" class="peg">CITAS ✓</div><div id="pg3" class="peg">24 H</div></div>
        <div id="ctabox"><div class="marca"><img src="assets/logo.svg"/>norte.local</div><div class="coment">COMENTA <em>RECEPCIÓN</em></div></div>'''
    clips.append(f'<div id="s{gi}" class="esc clip" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="0"><svg class="lienzo" viewBox="0 0 1080 1920" data-layout-allow-overflow><g id="z{gi}">{svg}</g></svg>{extra}</div>')
    # empujón suave de cámara en cada plano (como los zooms del original)
    J(f'tl.fromTo("#z{gi}", {{ scale: 1.0 }}, {{ scale: 1.045, svgOrigin: "540 1000", duration: {b-a:.2f}, ease: "none" }}, {a:.3f});')
    for tr in g:
        for q in quien: bocas_de.setdefault(q, []).extend([w for w in W if w["tr"] == tr["i"]])

# boca: abierta/cerrada siguiendo cada palabra
for q, ws in bocas_de.items():
    for w in ws:
        d = max(0.1, w["t1"] - w["t0"]); n = max(1, int(d / 0.16))
        for k in range(n):
            t = w["t0"] + k * d / n
            J(f'tl.set("#{q}_ba", {{ opacity: 1 }}, {t:.3f}); tl.set("#{q}_bc", {{ opacity: 0 }}, {t:.3f});')
            J(f'tl.set("#{q}_ba", {{ opacity: 0 }}, {t + d/n*0.6:.3f}); tl.set("#{q}_bc", {{ opacity: 1 }}, {t + d/n*0.6:.3f});')

def gi_de(plano_nombre, n=0):
    return [k for k, g in enumerate(grupos) if g[0]["plano"] == plano_nombre][n]
def tw(frag, tr=None, n=0):
    return [w for w in W if frag.lower() in w["w"].lower() and (tr is None or w["tr"] == tr)][n]["t0"]
def vibra(sel, t0, dur, a=7):
    J(f'tl.fromTo("{sel}", {{ rotation: -{a} }}, {{ rotation: {a}, transformOrigin: "50% 50%", duration: 0.05, yoyo: true, repeat: {max(1, int(dur/0.05)) | 1}, ease: "none" }}, {t0:.3f});')
def punch(sel, t, sc=1.1, o="540 1000"):
    J(f'tl.fromTo("{sel}", {{ scale: 1 }}, {{ scale: {sc}, svgOrigin: "{o}", duration: 0.18, ease: "back.out(2.5)" }}, {t:.3f});')
def shake(sel, t, n=6, a=14):
    J(f'tl.fromTo("{sel}", {{ x: 0 }}, {{ x: {a}, duration: 0.04, yoyo: true, repeat: {n}, ease: "none" }}, {t:.3f});')

# ---------------- animaciones ----------------
def todos(nombre): return [k for k, g in enumerate(grupos) if g[0]["plano"] == nombre]
k = gi_de("intro")
J(f'tl.fromTo("#p{k}cam", {{ y: 0 }}, {{ y: -16, duration: 0.22, yoyo: true, repeat: {int(cortes[k+1]/0.22) | 1}, ease: "sine.inOut" }}, 0);')
J(f'tl.fromTo("#z{k}", {{ scale: 1.18 }}, {{ scale: 1.0, svgOrigin: "540 1000", duration: 0.45, ease: "power3.out" }}, 0);')
k = gi_de("intro_tres")
for sel, t in (("a", cortes[k] + 0.02), ("b", tw("cliente") - 0.05), ("c", tw("comercial") - 0.05)):
    J(f'tl.fromTo("#p{k}{sel}", {{ y: 600 }}, {{ y: 0, duration: 0.3, ease: "back.out(2)" }}, {t:.3f});')
k = gi_de("intro_tres2"); punch(f"#z{k}", cortes[k] + 0.05, 1.12, "540 1200")
for nombre in ("rot_pili", "rot_cli", "rot_com"):
    k = gi_de(nombre); vibra(f"#p{k}cam", cortes[k], 0.7, 2.5)
    J(f'tl.fromTo("#p{k}r", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08, yoyo: true, repeat: 9 }}, {cortes[k]:.3f});')
for k in todos("seria") + todos("seria2"): punch(f"#z{k}", cortes[k] + 0.05, 1.06)
for nombre in ("grita", "grita2", "grita_cerca"):
    k = gi_de(nombre); shake(f"#p{k}cam", cortes[k] + 0.05, 7, 14)
for nombre, pal in (("grita", "diez"), ("grita2", "nueve")):
    k = gi_de(nombre); J(f'tl.fromTo("#p{k}cal", {{ scale: 0, svgOrigin: "860 555" }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {tw(pal) - 0.3:.3f});')
k = gi_de("grita2"); J(f'tl.fromTo("#p{k}wa", {{ y: 300, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {tw("WhatsApp.") - 0.4:.3f});')
k = gi_de("pili_drama"); shake(f"#z{k}", cortes[k] + 0.05, 9, 10)
k = gi_de("cli_ok"); shake(f"#z{k}", cortes[k] + 0.05, 7, 8)
k = gi_de("susurro"); J(f'tl.fromTo("#z{k}", {{ rotation: 0 }}, {{ rotation: -4, svgOrigin: "540 1000", duration: 0.3 }}, {cortes[k]:.3f});')
k = gi_de("lio"); J(f'tl.fromTo("#z{k}", {{ rotation: -2 }}, {{ rotation: 2, svgOrigin: "540 1000", duration: 0.2, yoyo: true, repeat: 5 }}, {cortes[k]:.3f});')
for k in todos("cuelga"):
    J(f'tl.fromTo("#z{k}", {{ scale: 1.6 }}, {{ scale: 1.0, svgOrigin: "540 1020", duration: 0.25, ease: "back.out(3)" }}, {cortes[k]:.3f});')
for nombre in ("puerta", "puerta2", "puerta3"):
    k = gi_de(nombre)
    for h in range(3):
        J(f'tl.fromTo("#p{k}puh{h}", {{ x: 380 }}, {{ x: 0, duration: 0.22, ease: "back.out(2)" }}, {cortes[k] + h*0.07:.3f});')
    if nombre != "puerta3": vibra(f"#p{k}cam", cortes[k] + 0.3, 0.4, 1.5)
k = gi_de("com_heroe"); punch(f"#z{k}", cortes[k] + 0.05, 1.1)
k = gi_de("com_enfado"); shake(f"#z{k}", cortes[k] + 0.05, 9, 16)
TRCTA = [tr["i"] for tr in TR if tr["plano"] == "cta"][0]
for i, fr in enumerate(("llamadas", "WhatsApp", "citas", "Veinticuatro")):
    J(f'tl.fromTo("#pg{i}", {{ scale: 0, rotation: {(-1)**i*20} }}, {{ scale: 1, rotation: {(-1)**i*-4}, duration: 0.28, ease: "back.out(3)" }}, {tw(fr, tr=TRCTA) - 0.05:.3f});')
t_com = tw("Comenta")
J(f'tl.fromTo("#ctabox", {{ y: 80, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {t_com - 0.1:.3f});')
J(f'tl.to(".pegs", {{ opacity: 0, duration: 0.2 }}, {t_com - 0.1:.3f});')
J(f'tl.fromTo("#ctabox .coment", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.25, yoyo: true, repeat: 5 }}, {t_com + 0.4:.3f});')

# ---------------- rótulo de arriba + frase (como el original: rojo y debajo la frase en mayúsculas) ----------------
pages = []
for tr in TR:
    if tr["q"] == "fx":
        pages.append([{"w": tr["txt"], "t0": tr["t0"] + 0.06, "fx": True}]); continue
    ws = [w for w in W if w["tr"] == tr["i"]]; cur = []
    for i, w in enumerate(ws):
        cur.append(w)
        largo = len(" ".join(x["w"] for x in cur)); sig = len(ws[i + 1]["w"]) + 1 if i + 1 < len(ws) else 0
        if largo + sig > 40 or (w["w"][-1] in ".?!:" and largo > 14 and i < len(ws) - 2) or i == len(ws) - 1:
            pages.append(cur); cur = []
caps = []
for k, p in enumerate(pages):
    t0 = max(0, p[0]["t0"] - 0.08); t1 = pages[k + 1][0]["t0"] - 0.08 if k + 1 < len(pages) else T
    txt = " ".join(w["w"] for w in p).upper()
    cls = "frase fx" if p[0].get("fx") else "frase"
    caps.append(f'<div class="{cls} clip" data-start="{t0:.3f}" data-duration="{t1-t0:.3f}" data-track-index="9">{txt}</div>')

sfx = []
def fx(nombre, t, vol=0.6, dur=1.0):
    sfx.append(f'<audio class="clip" src="assets/{nombre}" data-start="{max(0,t):.3f}" data-duration="{dur}" data-volume="{vol}" data-track-index="{12+len(sfx)}"></audio>')
fx("whoosh.mp3", 0.0, 0.3, 0.5)
k = gi_de("intro_tres")
fx("pop.mp3", cortes[k], 0.4, 0.4)
for frag in ("cliente", "comercial"): fx("pop.mp3", tw(frag), 0.4, 0.4)
fx("impact-bass-1.mp3", cortes[gi_de("intro_tres2")], 0.4, 0.8)
for nombre in ("rot_pili", "rot_cli", "rot_com"): fx("ring.wav", cortes[gi_de(nombre)], 0.3, 0.9)
for nombre in ("grita", "grita2", "grita_cerca"): fx("impact-bass-2.mp3", cortes[gi_de(nombre)], 0.45, 0.8)
fx("chime.mp3", tw("diez"), 0.4, 0.9); fx("chime.mp3", tw("nueve"), 0.4, 0.9); fx("notification.mp3", tw("WhatsApp.") - 0.3, 0.4, 1.0)
fx("glitch-1.mp3", cortes[gi_de("pili_drama")], 0.25, 0.5)
fx("whoosh.mp3", cortes[gi_de("paco_asoma")] - 0.05, 0.3, 0.5)
for k in todos("cuelga") + [gi_de("puerta3")]: fx("click.mp3", cortes[k] + 0.03, 0.8, 0.4)
for nombre in ("puerta", "puerta2"): fx("ring.wav", cortes[gi_de(nombre)] + 0.25, 0.3, 0.6)
fx("boing.wav", cortes[gi_de("com_enfado")] + 0.05, 0.4, 0.6)
for fr in ("llamadas", "WhatsApp", "citas", "Veinticuatro"): fx("pop.mp3", tw(fr, tr=TRCTA), 0.45, 0.4)
fx("sparkle.mp3", t_com, 0.45, 1.0)

calavera = f'<svg class="cal" viewBox="0 0 100 100"><path d="M50 8 C24 8 10 26 12 48 C13 60 20 66 24 70 L26 84 L74 84 L76 70 C80 66 87 60 88 48 C90 26 76 8 50 8 Z" fill="#f4f4f4" stroke="{K}" stroke-width="5"/><ellipse cx="35" cy="48" rx="10" ry="12" fill="{K}"/><ellipse cx="65" cy="48" rx="10" ry="12" fill="{K}"/><path d="M50 58 L45 68 L55 68 Z" fill="{K}"/><path d="M38 84 L38 74 M50 84 L50 74 M62 84 L62 74" stroke="{K}" stroke-width="4"/></svg>'
html = f'''<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Bangers"; src: url("assets/fonts/bangers.woff2") format("woff2"); }}
      @font-face {{ font-family: "Comic Neue"; font-weight: 700; src: url("assets/fonts/comicneue700.woff2") format("woff2"); }}
      @font-face {{ font-family: "Gochi Hand"; src: url("assets/fonts/gochihand.woff2") format("woff2"); }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #fff; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #fff; }}
      .esc {{ position: absolute; inset: 0; overflow: hidden; background: #fff; }}
      svg.lienzo {{ position: absolute; inset: 0; width: 1080px; height: 1920px; }}
      #banda {{ position: absolute; top: 0; left: 0; right: 0; height: 350px; background: #fff; z-index: 7; }}
      #cabecera {{ position: absolute; top: 96px; left: 0; right: 0; z-index: 8; display: flex; justify-content: center; align-items: center; gap: 14px; font-family: "Bangers"; font-size: 104px; letter-spacing: 3px; color: #e0262b; }}
      #cabecera .cal {{ width: 92px; height: 92px; }}
      .frase {{ position: absolute; top: 218px; left: 60px; right: 60px; z-index: 8; text-align: center; font-family: "Comic Neue"; font-weight: 700; font-size: 54px; line-height: 1.12; color: {K}; letter-spacing: 1px; }}
      .frase.fx {{ color: #8a8a8a; font-style: italic; }}
      .pegs {{ position: absolute; inset: 0; z-index: 6; }}
      .peg {{ position: absolute; background: #2e9e57; color: #fff; font-family: "Bangers"; font-size: 80px; letter-spacing: 2px; padding: 4px 30px; border: 7px solid {K}; border-radius: 18px; }}
      #pg0 {{ top: 440px; left: 60px; }} #pg1 {{ top: 600px; right: 50px; background: #128c4a; }} #pg2 {{ top: 1420px; left: 60px; background: #2c3e8f; }} #pg3 {{ top: 1580px; right: 70px; background: {NAR}; }}
      #ctabox {{ position: absolute; left: 0; right: 0; top: 430px; z-index: 7; display: flex; flex-direction: column; align-items: center; gap: 26px; }}
      #ctabox .marca {{ display: flex; align-items: center; gap: 16px; font-family: "Inter"; font-weight: 900; font-size: 70px; color: {K}; }}
      #ctabox .marca img {{ width: 90px; height: 90px; }}
      #ctabox .coment {{ background: {K}; color: #fff; font-family: "Bangers"; font-size: 104px; letter-spacing: 3px; padding: 6px 40px 10px; border-radius: 24px; }}
      #ctabox .coment em {{ font-style: normal; color: #ffd23f; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
      {chr(10).join(clips)}
      <div id="banda"></div><div id="cabecera">ESPERA AL FINAL… {calavera}</div>
      {chr(10).join(caps)}
      <audio id="voz" class="clip" src="assets/voz.wav" data-start="0" data-duration="{T}" data-volume="1" data-track-index="10"></audio>
      <audio id="musica" class="clip" src="assets/musica.mp3" data-start="0" data-duration="{T}" data-media-start="0" data-volume="0.07" data-fade-out="1" data-track-index="11"></audio>
      {chr(10).join(sfx)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in js)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>'''
open(f"{BASE}/p/index.html", "w").write(html)
print("planos", len(grupos), "frases", len(pages), "efectos", len(sfx), "T", T, "cortes/10s", round(10 * (len(grupos) - 1) / T, 1))
