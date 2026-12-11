"""Genera es.py y en.py del 025 (2D plano; T = tiendita del banco, D = estación de tren europea, nueva 11 dic.)."""
import pprint
G = "/home/claude/asterisk-media/guiones/025_oxxo_europa"
I = G + "/img/"
LG = "/home/claude/asterisk-media/logos/"
RED, GREEN, WHITE = (229, 9, 20), (40, 170, 90), (255, 255, 255)
CORAL, YEL = (232, 92, 74), (255, 205, 40)
T_, D_ = I + "t_tiendita.jpg", I + "d_estacion.jpg"
# Puntos (cuadro 1080x1920). Tiendita: frente del mostrador (918, 1434), letrero inclinado (890, 550).
# Estación: reloj (875, 665), letrero en blanco del kiosco (799, 865), vitrina (688, 1162), tren (210, 956),
# viajero izq. (200, 1400), viajera der. (900, 1450); techo empieza y≈459, cielo azul liso arriba.
OXL = dict(kind="logo", src=LG + "oxxo.png", x=905, y=1440, w=270, h=120, pin=True, still=True, sfx=False)

T = dict(
 es=dict(
  id_line="025 · El asterisco de OXXO (#9): de tu esquina a Suiza — español (Con Asterisco).",
  lang="es-419", tag="ES", voice="em_santa", speed=1.12, brand="CON ASTERISCO",
  lex={"OXXO": "oxo", "FEMSA": "fémsa"},
  series="EL ASTERISCO DE · OXXO", card="FUENTES",
  sources=["Form 20-F 2025 de FEMSA (SEC): Item 4, Proximity Americas y Proximity Europe",
           '"Nuestra cuenta / lectura": del canal', "No patrocinado"],
  h0=["DE TU ESQUINA…", "A *SUIZA*"], k774=("774", "KIOSCOS EN SUIZA"),
  h1=["*MISMO* DUEÑO"], fem=("FEMSA", "MISMO DUEÑO"), mx="OXXO EN MÉXICO", eu="PUNTOS DE VENTA EN EUROPA",
  badge="INFORME ANUAL 2025", mill="",
  bub2="Comenta una empresa ↓", who="TÚ",
  ch4="01 · ¿DE QUIÉN ES?", h4=["POR CADA *9*…"], uno=("1", "EN EUROPA"), cuenta="NUESTRA CUENTA",
  h5=["¿DÓNDE LOS", "*PONE*?"],
  ch6="02 · VENDE PASO", h6=["VENDE *PASO*"], paso=("MUCHO PASO", "SU INFORME"), tren=("TRENES", "Y ESTACIONES DE SERVICIO"),
  lect="NUESTRA LECTURA", mor=["NO VENDE TIENDAS.", "VENDE *PASO*."],
  h8=["¿CUÁNTOS OXXO", "HAY EN TU *CAMINO*?"], bub8="Entre mi casa y mi trabajo hay ___ OXXO", fol="+ SEGUIR · #10 PRONTO",
  lines=[
   [dict(text="El OXXO de tu esquina…", pause=0.3),
    dict(text="[#sui] y setecientos setenta y cuatro kioscos en Suiza…", pause=0.3),
    "[#mismo] tienen el mismo dueño."],
   ["Se llama [#fem] FEMSA. Al cierre de 2025 tenía [#mx] más de veinticuatro mil OXXO en México…",
    "[#eu] y dos mil setecientos cincuenta y cinco puntos de venta en cinco países de Europa."],
   ["[#cta] Comenta una empresa y le buscamos su asterisco."],
   ["Nuestra cuenta: [#nueve] por cada nueve OXXO en México… [#uno] tiene uno en Europa."],
   [dict(text="Pero lo raro no es el país…", pause=0.3), "[#donde] es dónde los pone."],
   ["Su informe lo dice: [#paso] en lugares de mucho paso, [#tren] como estaciones de tren y de servicio.",
    "[#lect] Igual que tu OXXO… en la esquina por donde pasas."],
   [dict(text="No vende tiendas…", pause=0.3), "[#mor] vende paso."],
   ["[#ask] ¿Cuántos OXXO hay entre tu casa y tu trabajo? Sígueme para el próximo asterisco."],
  ]),
 en=dict(
  id_line="025 · The Asterisk of OXXO (#9): from Mexico's corner to Switzerland — English (With an Asterisk).",
  lang="en-us", tag="EN", voice="af_heart", speed=1.05, brand="WITH AN ASTERISK",
  lex={"OXXO": "Ox-oh", "FEMSA": "Fem-sah"},
  series="THE ASTERISK OF · OXXO", card="SOURCES",
  sources=["FEMSA 2025 Form 20-F (SEC): Item 4, Proximity Americas & Proximity Europe",
           '"Our math / our read": the channel\'s', "Not sponsored"],
  h0=["MEXICO'S CORNER…", "IN *SWITZERLAND*?"], k774=("774", "KIOSKS IN SWITZERLAND"),
  h1=["*SAME* OWNER"], fem=("FEMSA", "SAME OWNER"), mx="OXXO STORES IN MEXICO", eu="OUTLETS IN EUROPE",
  badge="ANNUAL REPORT 2025", mill="",
  bub2="Comment a company ↓", who="YOU",
  ch4="01 · WHO OWNS IT?", h4=["FOR EVERY *9*…"], uno=("1", "IN EUROPE"), cuenta="OUR MATH",
  h5=["WHERE DOES", "IT *PUT* THEM?"],
  ch6="02 · IT SELLS TRAFFIC", h6=["IT SELLS *TRAFFIC*"], paso=("HIGH TRAFFIC", "ITS REPORT"), tren=("TRAINS", "AND SERVICE STATIONS"),
  lect="OUR READ", mor=["IT DOESN'T SELL STORES.", "IT SELLS *TRAFFIC*."],
  h8=["THE STORE YOU", "PASS *EVERY DAY*?"], bub8="The store I pass every day: ___", fol="+ FOLLOW · #10 SOON",
  lines=[
   [dict(text="Mexico's biggest corner-store chain…", pause=0.3),
    dict(text="[#sui] and seven hundred seventy-four kiosks in Switzerland…", pause=0.3),
    "[#mismo] have the same owner."],
   ["It's called [#fem] FEMSA. At the end of 2025, it had [#mx] over twenty-four thousand OXXO stores in Mexico…",
    "[#eu] and two thousand seven hundred fifty-five outlets in five European countries."],
   ["[#cta] Comment a company and we'll find its asterisk."],
   ["Our math: [#nueve] for every nine OXXO stores in Mexico… [#uno] it has one outlet in Europe."],
   [dict(text="But the weird part isn't the country…", pause=0.3), "[#donde] it's where it puts them."],
   ["Its own report says it: [#paso] high-traffic spots, [#tren] like train and service stations.",
    "[#lect] Same as an OXXO… on the corner you walk past."],
   [dict(text="It doesn't sell stores…", pause=0.3), "[#mor] it sells foot traffic."],
   ["[#ask] What's the convenience store you pass every single day? Follow for the next asterisk."],
  ]))


def beats(t):
    L = t["lines"]
    row = [dict(kind="logo", src=LG + "oxxo.png", x=330 + (i % 3) * 210, y=930 + (i // 3) * 120, w=170, h=80,
                cue="nueve", delay=0.06 * i, still=True, sfx=(i == 0)) for i in range(9)]
    return [
     # 1 · Gancho: tiendita con OXXO → corte a la estación en "Suiza"
     dict(scene="v4", p=dict(
        bg=[dict(src=T_, z=(1.12, 1.2), c0=(0.62, 0.6), c1=(0.66, 0.62), shade=(1.5, 1.0)),
            dict(src=D_, cue="sui", z=(1.05, 1.12), c0=(0.6, 0.55), c1=(0.62, 0.55), shade=(1.2, 1.0))],
        heads=[dict(lines=t["h0"])],
        props=[dict(OXL, out="sui"),
               dict(kind="tag", x=700, y=1100, big=t["k774"][0], small=t["k774"][1], cue="sui", delay=0.3, s=1.0)]),
        lines=L[0]),
     # 2 · Primer remate: contadores sobre la estación oscurecida
     dict(scene="v4", p=dict(
        bg=[dict(src=D_, z=(1.12, 1.2), c0=(0.55, 0.5), c1=(0.5, 0.48), shade=(3.0, 2.8))],
        heads=[dict(lines=t["h1"])],
        props=[dict(kind="tag", x=540, y=800, big=t["fem"][0], small=t["fem"][1], cue="fem", s=0.95),
               dict(kind="counter", x=540, y=1100, to=24297, dec=0, count=1.2, cue="mx", col=WHITE, size=150,
                    label=t["mx"], label_size=40, label_col=WHITE),
               dict(kind="counter", x=540, y=1420, to=2755, dec=0, count=1.0, cue="eu", col=WHITE, size=150,
                    label=t["eu"], label_size=40, label_col=WHITE),
               dict(kind="badge", x=540, y=1640, txt=t["badge"], col=RED, cue="eu", delay=0.8)]),
        lines=L[1]),
     # 3 · CTA: viajeros corriendo
     dict(scene="v4", p=dict(
        bg=[dict(src=D_, z=(1.3, 1.38), c0=(0.3, 0.68), c1=(0.36, 0.7), shade=(1.8, 1.0))],
        heads=[dict(lines=t["h1"])],
        props=[dict(kind="bubble", x=560, y=1600, txt=t["bub2"], who=t["who"], delay=0.2)]),
        lines=L[2]),
     # 4 · 01 ¿De quién es?: fila de 9 logos + "1 en Europa"
     dict(scene="v4", p=dict(chapter=t["ch4"],
        bg=[dict(src=D_, z=(1.15, 1.1), c0=(0.5, 0.55), shade=(3.2, 3.2))],
        heads=[dict(lines=t["h4"])],
        props=row + [dict(kind="tag", x=540, y=1420, big=t["uno"][0], small=t["uno"][1], cue="uno", s=1.0),
                     dict(kind="tag", x=540, y=1700, big=t["cuenta"], small="", cue="uno", delay=0.5, s=0.6)]),
        lines=L[3]),
     # 5 · Re-gancho: zoom al reloj
     dict(scene="v4", p=dict(
        bg=[dict(src=D_, z=(1.5, 1.9), c0=(0.78, 0.38), c1=(0.8, 0.36), shade=(1.3, 1.0))],
        heads=[dict(lines=t["h5"], top=1470)],
        props=[]),
        lines=L[4]),
     # 6 · 02 Vende paso: zoom a la gente que corre y al kiosco
     dict(scene="v4", p=dict(chapter=t["ch6"],
        bg=[dict(src=D_, z=(1.25, 1.35), c0=(0.55, 0.62), c1=(0.6, 0.6), shade=(1.8, 1.4))],
        heads=[dict(lines=t["h6"])],
        props=[dict(kind="tag", x=560, y=1000, big=t["paso"][0], small=t["paso"][1], cue="paso", s=0.9),
               dict(kind="tag", x=560, y=1250, big=t["tren"][0], small=t["tren"][1], cue="tren", s=0.9),
               dict(kind="badge", x=540, y=1560, txt=t["lect"], col=RED, cue="lect")]),
        lines=L[5]),
     # 7 · Moraleja: plano general bajo, titular abajo
     dict(scene="v4", p=dict(
        bg=[dict(src=D_, z=(1.1, 1.04), c0=(0.55, 0.42), shade=(0.6, 2.3))],
        heads=[dict(lines=t["mor"], top=1470)],
        props=[dict(kind="tag", x=540, y=1380, big=t["lect"], small="", cue="mor", delay=0.4, s=0.65)]),
        lines=L[6]),
     # 8 · Pregunta + bucle: vuelve la tiendita del cuadro 0
     dict(scene="v4", p=dict(
        bg=[dict(src=T_, z=(1.2, 1.12), c0=(0.66, 0.62), c1=(0.62, 0.6), shade=(1.5, 1.0))],
        heads=[dict(lines=t["h8"]), dict(cue="ask", delay=3.2, lines=t["h0"])],
        props=[OXL,
               dict(kind="bubble", x=540, y=1650, txt=t["bub8"], who=t["who"], cue="ask", delay=0.3, out="ask", type=1.2),
               dict(kind="badge", x=540, y=1810, txt=t["fol"], col=RED, cue="ask", delay=1.6)]),
        lines=L[7]),
    ]


for L, t in T.items():
    S = dict(id="025_oxxo_europa", lang=t["lang"], lang_tag=t["tag"], voice=t["voice"], speed=t["speed"],
             brand=t["brand"], lexicon=t["lex"], v4=dict(series=t["series"], ep="#9", style="v5-2d-ia"),
             camera=dict(push=0.025, enter=0.06, punch=["sui", "fem", "nueve", "donde", "mor"], shake=["sui"]),
             music=dict(style="groove", bpm=104, gain=0.15, duck=0.6),
             sfx=[("sui", "boom", 0.0), ("mismo", "pop", 0.0), ("fem", "pop", 0.0), ("mx", "whoosh", 0.0),
                  ("eu", "whoosh", 0.0), ("uno", "boom", 0.0), ("donde", "whoosh", 0.0), ("paso", "pop", 0.0),
                  ("tren", "pop", 0.0), ("mor", "pop", 0.2)],
             tail=3.6, card_dur=1.9, card_title=t["card"], sources_card=t["sources"], beats=beats(t))
    head = (f'"""{t["id_line"]}\n2D plano: T = tiendita (banco), D = estación de tren europea (banco/2d_estacion_tren_kiosco_europa.jpg, nueva 11 dic.).\n'
            f'Fuentes: Form 20-F 2025 de FEMSA (SEC EDGAR), re-verificado textual el 11 dic. 2026 (~18:45 ET). Ver libro_de_afirmaciones.md."""\n')
    open(f"{G}/{L}.py", "w").write(head + "SPEC = " + pprint.pformat(S, width=120, sort_dicts=False) + "\n")
    print("ok", L)
