"""Genera es.py y en.py del 022 (2D plano; A = planta embotelladora con lata gigante, nueva 4 dic.)."""
import pprint
G = "/home/claude/asterisk-media/guiones/022_monster_latas"
I = G + "/img/"
LG = "/home/claude/asterisk-media/logos/"
RED, GREEN, WHITE = (229, 9, 20), (40, 170, 90), (255, 255, 255)
CORAL, MINT, YEL = (232, 92, 74), (120, 235, 160), (255, 205, 40)
A, A2 = I + "a_planta.jpg", I + "a_planta_alta.jpg"   # A2 = A con 187 px de pared extra arriba (en el cuadro)
# Puntos útiles en A (cuadro 1080x1920): lata gigante (749, 1104) ~400 de ancho, tapa y≈672, base y≈1546;
# trabajador cara (240, 1325); banda de latas chicas (240, 979). En A2 todo baja 187 px.
D = 187
CAN2 = dict(kind="logo", src=LG + "monster.png", x=749, y=1080 + D, w=330, h=150, pin=True, still=True, sfx=False)
CAN = dict(CAN2, y=1080)

T = dict(
 es=dict(
  id_line="022 · El asterisco de Monster (#8): se queda 23 de cada dólar… sin fábrica — español (Con Asterisco).",
  lang="es-419", tag="ES", voice="em_santa", speed=1.12, brand="CON ASTERISCO",
  lex={"Monster": "Mónster"},
  series="EL ASTERISCO DE · MONSTER", card="FUENTES",
  sources=["Form 10-K 2025 de Monster Beverage (SEC): estado de resultados, Items 1 y 1A, Note 2",
           '"Nuestra cuenta / lectura": del canal', "No patrocinado"],
  h0=["DE CADA $1", "SE QUEDA…", "[¿¢?]"], q=("SE QUEDA", "¿¢?"), otros="LO HACEN OTROS",
  h1=["LE ENTRARON…"], cnt_lab="VENTAS NETAS 2025", mill=" M",
  bub2="Comenta una empresa ↓", who="TÚ",
  h3=["ESE DÓLAR", "TIENE [TRUCO]"], chain=["TÚ", "TIENDA", "EMBOTELLADOR", "MONSTER"],
  ch4="02 · QUIÉN LE PAGA", h4=["¿QUIÉN *LE PAGA*?"],
  emb=("15% + 10%", "2 EMBOTELLADORES DE COCA-COLA"), one4="≈1 DE CADA 4 $", ko="DUEÑA DE ~21%",
  suma="NUESTRA SUMA: 15% + 10%",
  h5=["DE CADA *$1*…"], c77="FABRICAR, OPERAR E IMPUESTOS", eq="$1.00 − 77¢ = 23¢", keep=("SE QUEDA", "23¢"),
  lect="NUESTRA LECTURA", mor=["VENDE LA MARCA.", "OTROS LA [LLENAN]."],
  h7=["¿A CUÁNTO ESTÁ", "LA LATA EN TU [CIUDAD]?"], bub7="En mi ciudad la lata cuesta $___", fol="+ SEGUIR · #9 PRONTO",
  lines=[
   [dict(text="De cada dólar que le entra a Mónster…", pause=0.3),
    dict(text="[#q] se queda con unos veintitrés centavos.", pause=0.3),
    "Y la mayoría de sus latas… [#otros] las hace alguien más."],
   ["En 2025 le entraron [#m] más de ocho mil millones de dólares."],
   ["[#cta] Comenta una empresa y le buscamos su asterisco."],
   [dict(text="Pero ojo: [#truco] ese dólar tiene truco…", pause=0.3),
    "no es lo que pagas tú: [#mon] es lo que le pagan a Mónster."],
   ["¿Y quién le paga? [#emb] Cerca de uno de cada cuatro dólares, dos embotelladores de Coca-Cola.",
    dict(text="", pause=0.2), "Y la propia [#ko] Coca-Cola es dueña de casi el veintiuno por ciento de Mónster."],
   ["Fabricar, operar e impuestos [#c77] se llevan setenta y siete centavos.", dict(text="", pause=0.2),
    "[#c23] Le quedan veintitrés."],
   [dict(text="Mónster vende la marca…", pause=0.3), "[#mor] otros la llenan."],
   ["[#ask] ¿A cuánto está la lata en tu ciudad?", "Y mándaselo a quien no arranca sin su Mónster."],
  ]),
 en=dict(
  id_line="022 · The Asterisk of Monster (#8): keeps 23 cents of every dollar… without the factory — English (With an Asterisk).",
  lang="en-us", tag="EN", voice="af_heart", speed=1.05, brand="WITH AN ASTERISK", lex={},
  series="THE ASTERISK OF · MONSTER", card="SOURCES",
  sources=["Monster Beverage 2025 Form 10-K (SEC): income statement, Items 1 & 1A, Note 2",
           '"Our math / our read": the channel\'s', "Not sponsored"],
  h0=["OF EVERY $1", "IT KEEPS…", "[¿¢?]"], q=("IT KEEPS", "¿¢?"), otros="MADE BY OTHERS",
  h1=["CAME IN…"], cnt_lab="NET SALES 2025", mill="M",
  bub2="Comment a company ↓", who="YOU",
  h3=["THAT DOLLAR", "HAS A [CATCH]"], chain=["YOU", "STORE", "BOTTLER", "MONSTER"],
  ch4="02 · WHO PAYS", h4=["WHO *PAYS* IT?"],
  emb=("15% + 10%", "2 COCA-COLA BOTTLERS"), one4="≈1 IN 4 $", ko="OWNS ~21%",
  suma="OUR MATH: 15% + 10%",
  h5=["OF EVERY *$1*…"], c77="MAKING, RUNNING & TAXES", eq="$1.00 − 77¢ = 23¢", keep=("IT KEEPS", "23¢"),
  lect="OUR READ", mor=["SELL THE BRAND.", "LET OTHERS [FILL IT]."],
  h7=["MONSTER", "OR [RED BULL]?"], bub7="Team ___", fol="+ FOLLOW · #9 SOON",
  lines=[
   [dict(text="Of every dollar that comes into Monster…", pause=0.3),
    dict(text="[#q] it keeps about twenty-three cents.", pause=0.3),
    "And most of its cans… [#otros] someone else makes."],
   ["In 2025, [#m] more than eight billion dollars came in."],
   ["[#cta] Comment a company and we'll find its asterisk."],
   [dict(text="But here's the catch: [#truco] that dollar isn't what you pay at the store…", pause=0.3),
    "[#mon] it's what Monster gets paid."],
   ["So who pays it? [#emb] About one in every four dollars comes from two Coca-Cola bottlers.",
    dict(text="", pause=0.2), "And [#ko] Coca-Cola itself owns almost twenty-one percent of Monster."],
   ["Making it, running it and taxes [#c77] take seventy-seven cents.", dict(text="", pause=0.2),
    "[#c23] Twenty-three stay."],
   [dict(text="Monster sells the brand…", pause=0.3), "[#mor] others fill the can."],
   ["[#ask] Be honest: Monster or Red Bull?"],
  ]))


def fixl(L):
    out = []
    for g in L:
        ng = []
        for x in g:
            if isinstance(x, dict) and x["text"] == "":
                prev = ng.pop()
                ng.append(dict(text=prev, pause=x["pause"]) if isinstance(prev, str) else dict(prev, pause=x["pause"]))
            else:
                ng.append(x)
        out.append(ng)
    return out


def beats(t):
    L = fixl(t["lines"])
    ch = t["chain"]
    return [
     # 1 · Gancho: plano general (A2), logo real en la lata gigante, caja ¿¢?
     dict(scene="v4", p=dict(
        bg=[dict(src=A2, z=(1.0, 1.05), c0=(0.55, 0.55), c1=(0.57, 0.55), shade=(1.0, 1.0))],
        heads=[dict(lines=t["h0"])],
        props=[CAN2,
               dict(kind="tag", x=300, y=1060, big=t["q"][1], small=t["q"][0], cue="q", pin=True, s=1.05),
               dict(kind="badge", x=320, y=1230, txt=t["otros"], col=RED, cue="otros", pin=True)]),
        lines=L[0]),
     # 2 · Primer remate: zoom a la banda de latas chicas; contador $8,294 M
     dict(scene="v4", p=dict(
        bg=[dict(src=A, z=(1.25, 1.35), c0=(0.35, 0.52), c1=(0.42, 0.55), shade=(1.9, 1.3))],
        heads=[dict(lines=t["h1"])],
        props=[dict(kind="counter", x=540, y=1500, to=8294, dec=0, pre="$", suf=t["mill"], count=1.3, cue="m", col=WHITE,
                    size=160, label=t["cnt_lab"], label_size=40)]),
        lines=L[1]),
     # 3 · CTA: sigue hacia el trabajador
     dict(scene="v4", p=dict(
        bg=[dict(src=A, z=(1.35, 1.42), c0=(0.35, 0.62), c1=(0.32, 0.66), shade=(1.8, 1.0))],
        heads=[dict(lines=t["h1"])],
        props=[dict(kind="bubble", x=560, y=1580, txt=t["bub2"], who=t["who"], delay=0.2)]),
        lines=L[2]),
     # 4 · Re-gancho C10: fila TÚ → TIENDA → EMBOTELLADOR → MONSTER (se ilumina el último)
     dict(scene="v4", p=dict(
        bg=[dict(src=A, z=(1.2, 1.12), c0=(0.6, 0.6), c1=(0.6, 0.58), shade=(2.3, 1.6))],
        heads=[dict(lines=t["h3"])],
        props=[dict(kind="tag", x=540, y=820, big=ch[0], small="", cue="truco", delay=0.1, s=0.75),
               dict(kind="arrow", x0=540, y0=880, x1=540, y1=950, cue="truco", delay=0.3, col=YEL),
               dict(kind="tag", x=540, y=1010, big=ch[1], small="", cue="truco", delay=0.4, s=0.75),
               dict(kind="arrow", x0=540, y0=1070, x1=540, y1=1140, cue="truco", delay=0.6, col=YEL),
               dict(kind="tag", x=540, y=1200, big=ch[2], small="", cue="truco", delay=0.7, s=0.75),
               dict(kind="arrow", x0=540, y0=1260, x1=540, y1=1330, cue="mon", col=YEL),
               dict(kind="badge", x=540, y=1400, txt=ch[3] + "  $1", col=GREEN, cue="mon", delay=0.2)]),
        lines=L[3]),
     # 5 · 02 Quién le paga: organigrama sobre la imagen muy oscurecida
     dict(scene="v4", p=dict(chapter=t["ch4"],
        bg=[dict(src=A, z=(2.0, 2.06), c0=(0.2, 0.30), shade=(3.0, 3.0))],
        heads=[dict(lines=t["h4"])],
        props=[dict(kind="logo", src=LG + "monster.png", x=540, y=780, w=360, h=164, still=True, sfx=False),
               dict(kind="tag", x=300, y=1420, big=t["emb"][0], small=t["emb"][1], cue="emb", s=0.85),
               dict(kind="arrow", x0=330, y0=1330, x1=480, y1=900, cue="emb", delay=0.4, col=YEL),
               dict(kind="badge", x=300, y=1580, txt=t["one4"], col=GREEN, cue="emb", delay=0.9),
               dict(kind="logo", src=LG + "coca-cola.png", x=790, y=1410, w=330, h=103, cue="ko", still=True),
               dict(kind="arrow", x0=760, y0=1330, x1=610, y1=900, cue="ko", delay=0.3, col=CORAL),
               dict(kind="badge", x=790, y=1550, txt=t["ko"], col=RED, cue="ko", delay=0.6),
               dict(kind="tag", x=540, y=1740, big=t["suma"], small="", cue="emb", delay=1.4, s=0.6)]),
        lines=L[4]),
     # 6 · El dólar: zoom out a la lata; −77¢ y la ecuación; la caja ¿¢? se llena con 23¢
     dict(scene="v4", p=dict(
        bg=[dict(src=A, z=(1.15, 1.05), c0=(0.6, 0.58), c1=(0.58, 0.56), shade=(2.0, 1.6))],
        heads=[dict(lines=t["h5"])],
        props=[CAN,
               dict(kind="tag", x=540, y=1540, big="−77¢", small=t["c77"], cue="c77", out="c23", s=0.9),
               dict(kind="badge", x=540, y=1560, txt=t["eq"], col=GREEN, cue="c23"),
               dict(kind="tag", x=330, y=900, big=t["keep"][1], small=t["keep"][0], cue="c23", pin=True, s=1.1)]),
        lines=L[5]),
     # 7 · Moraleja: plano general bajo, titular abajo
     dict(scene="v4", p=dict(
        bg=[dict(src=A, z=(1.08, 1.02), c0=(0.55, 0.42), shade=(0.6, 2.3))],
        heads=[dict(lines=t["mor"], top=1470)],
        props=[CAN, dict(kind="tag", x=540, y=1380, big=t["lect"], small="", cue="mor", delay=0.4, s=0.65)]),
        lines=L[6]),
     # 8 · Pregunta + bucle: vuelve el cuadro 0
     dict(scene="v4", p=dict(
        bg=[dict(src=A2, z=(1.06, 1.0), c0=(0.57, 0.55), c1=(0.55, 0.55), shade=(1.0, 1.0))],
        heads=[dict(lines=t["h7"]), dict(cue="ask", delay=3.0, lines=t["h0"])],
        props=[CAN2,
               dict(kind="tag", x=300, y=1060, big=t["q"][1], small=t["q"][0], cue="ask", delay=3.0, pin=True, s=1.05),
               dict(kind="bubble", x=560, y=1650, txt=t["bub7"], who=t["who"], cue="ask", delay=0.3, out="ask", type=1.2),
               dict(kind="badge", x=540, y=1810, txt=t["fol"], col=RED, cue="ask", delay=1.6)]),
        lines=L[7]),
    ]


for L, t in T.items():
    S = dict(id="022_monster_latas", lang=t["lang"], lang_tag=t["tag"], voice=t["voice"], speed=t["speed"],
             brand=t["brand"], lexicon=t["lex"], v4=dict(series=t["series"], ep="#8", style="v5-2d-ia"),
             camera=dict(push=0.025, enter=0.06, punch=["q", "m", "truco", "ko", "c23"], shake=["q", "c23"]),
             music=dict(style="groove", bpm=104, gain=0.15, duck=0.6),
             sfx=[("q", "boom", 0.0), ("otros", "pop", 0.0), ("m", "whoosh", 0.0), ("truco", "whoosh", 0.0),
                  ("emb", "pop", 0.0), ("ko", "pop", 0.0), ("c77", "whoosh", 0.0), ("c23", "boom", 0.0),
                  ("mor", "pop", 0.2)],
             tail=3.6, card_dur=1.9, card_title=t["card"], sources_card=t["sources"], beats=beats(t))
    head = (f'"""{t["id_line"]}\n2D plano: A = planta embotelladora (banco/2d_planta_embotelladora_lata.jpg, nueva 4 dic.).\n'
            f'Fuentes: Form 10-K 2025 de Monster (SEC EDGAR), re-verificado textual el 4 dic. 2026. Ver libro_de_afirmaciones.md."""\n')
    open(f"{G}/{L}.py", "w").write(head + "SPEC = " + pprint.pformat(S, width=120, sort_dicts=False) + "\n")
    print("ok", L)
