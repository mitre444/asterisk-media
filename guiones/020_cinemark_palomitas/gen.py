"""Genera es.py y en.py del 020 (2D plano; A = dulcería de cine, B = dos puestos del banco) con el mismo plan visual."""
import pprint
G = "/home/claude/asterisk-media/guiones/020_cinemark_palomitas"
I = G + "/img/"
LOGO = "/home/claude/asterisk-media/logos/cinemark.png"
RED, GREEN, WHITE = (229, 9, 20), (40, 170, 90), (255, 255, 255)
MINT = (120, 235, 160)
HT = {}   # titular normal: A2 tiene más pared arriba
BOT = 1470
A, B = I + "a_dulceria.jpg", I + "b_puestos.jpg"
A2 = I + "a_dulceria_alta.jpg"   # A con 200 px más de pared arriba (planos generales): todo baja 187 px en el cuadro
# Puntos útiles de A en el cuadro 1080x1920: marquesina (540, 557) ~940x150; bote (240, 1250); boleto (869, 1392)
MARQ = dict(kind="logo", src=LOGO, x=540, y=744, w=620, h=120, pin=True, still=True, sfx=False)

T = dict(
 es=dict(
  id_line="020 · El asterisco de Cinemark (#6): ¿boleto o palomitas? — español (Con Asterisco).",
  lang="es-419", tag="ES", voice="em_santa", speed=1.12, brand="CON ASTERISCO",
  lex={"Cinemark": "Sínemark"},
  series="EL ASTERISCO DE · CINEMARK", card="FUENTES",
  sources=["Form 10-K 2025 de Cinemark Holdings, Inc. (SEC), Items 1 y 7", '"Nuestra cuenta": del canal', "No patrocinado"],
  h0=["¿BOLETO O", "[PALOMITAS]?"], keep=("AL CINE LE DEJA", "???"),
  h1=["PAGAS MÁS", "EN EL *BOLETO*…"], h1b=["…PERO CASI NO", "ES DEL [CINE]."],
  avg=("PROMEDIO EE. UU.", "2025 · POR ASISTENTE"), latam=("193 CINES", "EN 13 PAÍSES DE LATINOAMÉRICA"),
  h2=["ANTES DE LA", "*RESPUESTA*…"], bub2="Comenta una empresa ↓", who="TÚ",
  ch3="01 · EL BOLETO", h3=["CASI 6 DE CADA 10", "SE VAN EN LA *PELÍCULA*."],
  cut3=("−$6.10", "PELÍCULA Y PUBLICIDAD · 58%"), lab3="LE QUEDAN", math="NUESTRA CUENTA",
  h4=["AHORA, EL GIRO:", "[PALOMITAS]."],
  ch5="02 · LA DULCERÍA", h5=["INSUMOS: MENOS DE", "*19¢* POR DÓLAR."],
  cut5=("−$1.57", "INSUMOS · 18.9%"), lab5="LE QUEDAN",
  s6=("BOLETO", "$4.42"), s6b=("DULCERÍA", "$6.73"), h6=["GASTAS MENOS…", "PERO LE DEJA *MÁS*."],
  win="GANA LA DULCERÍA", pre6="ANTES DE SUELDOS Y RENTA",
  mor=["EL NEGOCIO ESTÁ", "EN LA [DULCERÍA]."], lect="NUESTRA LECTURA",
  h7=["¿ENTRAS SIN", "[PALOMITAS]?"], bub7="Sé honesto ↓", fol="+ SEGUIR · #7 MAÑANA",
  lines=[
   [dict(text="Tu boleto del cine…", pause=0.35), dict(text="[#p] o tus palomitas.", pause=0.3),
    dict(text="[#q] ¿Cuál le deja más al cine?", pause=0.3), "Ni se parecen."],
   ["En Sínemark, en Estados Unidos, pagas en promedio [#t] diez cincuenta y dos de boleto…",
    "[#d] y ocho treinta en dulcería.", "[#casi] Pero el boleto… casi no es del cine."],
   ["Antes de la respuesta: comenta qué empresa investigamos."],
   ["Casi seis de cada diez dólares del boleto [#cut] se van en la película y su publicidad.",
    "[#k] Al cine le quedan unos cuatro cuarenta y dos."],
   ["Ahora, el giro: [#g] las palomitas."],
   ["Los insumos le cuestan [#cut] menos de diecinueve centavos por dólar.", "[#k] Le quedan unos seis setenta y tres."],
   ["Gastas menos en dulcería… [#mas] pero le deja más al cine.", "[#mor] Antes de sueldos y renta: nuestra cuenta."],
   ["[#ask] Sé honesto: ¿entras al cine sin comprar palomitas?"],
  ]),
 en=dict(
  id_line="020 · The Asterisk of Cinemark (#6): ticket or popcorn? — English (With an Asterisk).",
  lang="en-us", tag="EN", voice="af_heart", speed=1.05, brand="WITH AN ASTERISK", lex={},
  series="THE ASTERISK OF · CINEMARK", card="SOURCES",
  sources=["Cinemark Holdings, Inc. 2025 Form 10-K (SEC), Items 1 & 7", '"Our math": the channel\'s', "Not sponsored"],
  h0=["TICKET OR", "[POPCORN]?"], keep=("THE THEATER KEEPS", "???"),
  h1=["YOU PAY MORE", "FOR THE *TICKET*…"], h1b=["…BUT IT BARELY", "BELONGS TO THE [THEATER]."],
  avg=("U.S. AVERAGE", "2025 · PER MOVIEGOER"), latam=None,
  h2=["BEFORE THE", "*ANSWER*…"], bub2="Comment a company ↓", who="YOU",
  ch3="01 · THE TICKET", h3=["ALMOST 60¢ OF EACH", "DOLLAR GOES TO THE *MOVIE*."],
  cut3=("−$6.10", "FILM & ADVERTISING · 58%"), lab3="IT KEEPS", math="OUR MATH",
  h4=["NOW THE TWIST:", "[POPCORN]."],
  ch5="02 · THE SNACKS", h5=["SUPPLIES: UNDER", "*19¢* PER DOLLAR."],
  cut5=("−$1.57", "SUPPLIES · 18.9%"), lab5="IT KEEPS",
  s6=("TICKET", "$4.42"), s6b=("SNACKS", "$6.73"), h6=["YOU SPEND LESS…", "BUT IT LEAVES *MORE*."],
  win="SNACKS WIN", pre6="BEFORE WAGES & RENT",
  mor=["THE MONEY IS", "IN THE [POPCORN]."], lect="OUR READ",
  h7=["NO POPCORN?", "[BE HONEST.]"], bub7="Be honest ↓", fol="+ FOLLOW · #7 TOMORROW",
  lines=[
   [dict(text="Your movie ticket…", pause=0.35), dict(text="[#p] or your popcorn.", pause=0.3),
    dict(text="[#q] Which one makes the theater more money?", pause=0.3), "It's not even close."],
   ["At Cinemark, the average ticket is [#t] ten fifty-two…",
    "[#d] and the average moviegoer spends eight thirty on snacks.", "[#casi] But the ticket… barely belongs to the theater."],
   ["Before the answer: comment a company we should dig into."],
   ["Almost sixty cents of every ticket dollar [#cut] go to the movie and its advertising.",
    "[#k] The theater keeps about four forty-two."],
   ["Now the twist: [#g] the popcorn."],
   ["Snack supplies cost it [#cut] less than nineteen cents per dollar.", "[#k] It keeps about six seventy-three."],
   ["You spend less on snacks… [#mas] but they leave the theater more.", "[#mor] Before wages and rent: our math."],
   ["[#ask] Be honest: can you watch a movie without popcorn?"],
  ]))


def beats(t):
    L = t["lines"]
    keep = dict(kind="tag", x=555, y=1300, big=t["keep"][1], small=t["keep"][0], pin=True, s=1.1)
    b2_props = [MARQ,
                dict(kind="counter", x=869, y=1560, to=10.52, dec=2, pre="$", count=1.0, cue="t", col=WHITE, size=150, pin=True),
                dict(kind="counter", x=240, y=1420, to=8.30, dec=2, pre="$", count=1.0, cue="d", col=WHITE, size=150, pin=True),
                dict(kind="tag", x=540, y=960, big=t["avg"][0], small=t["avg"][1], cue="t", delay=0.4, s=0.75)]
    if t["latam"]:
        b2_props.append(dict(kind="tag", x=540, y=960, big=t["latam"][0], small=t["latam"][1], cue="casi", s=0.75))
        b2_props[3]["out"] = "casi"
    return [
     # 1 · Gancho: la dulcería entera; logo real en la marquesina; caja ??? entre el bote y el boleto
     dict(scene="v4", p=dict(
        bg=[dict(src=A2, z=(1.0, 1.05), c0=(0.5, 0.5), c1=(0.5, 0.5), shade=(1.0, 1.0))],
        heads=[dict(lines=t["h0"], **HT)],
        props=[MARQ, dict(keep, cue="q")]),
        lines=L[0]),
     # 2 · Primer remate: contadores sobre el boleto y el bote
     dict(scene="v4", p=dict(
        bg=[dict(src=A2, z=(1.04, 1.08), c0=(0.50, 0.5), c1=(0.52, 0.5), shade=(1.0, 1.1))],
        heads=[dict(lines=t["h1"], **HT), dict(cue="casi", lines=t["h1b"], **HT)],
        props=b2_props),
        lines=L[1]),
     # 3 · CTA: de cerca a la fila
     dict(scene="v4", p=dict(
        bg=[dict(src=A, z=(1.4, 1.48), c0=(0.5, 0.55), c1=(0.52, 0.53), shade=(1.3, 1.0))],
        heads=[dict(lines=t["h2"])],
        props=[dict(kind="bubble", x=560, y=1560, txt=t["bub2"], who=t["who"], delay=0.3)]),
        lines=L[2]),
     # 4 · 01 El boleto: zoom al boleto; $10.52 se parte → $4.42
     dict(scene="v4", p=dict(chapter=t["ch3"],
        bg=[dict(src=A, z=(1.45, 1.52), c0=(0.8, 0.72), c1=(0.8, 0.70), shade=(1.3, 1.0))],
        heads=[dict(lines=t["h3"])],
        props=[dict(kind="counter", x=869, y=1360, to=10.52, dec=2, pre="$", count=0.8, col=WHITE, size=110, pin=True, out="cut"),
               dict(kind="tag", x=540, y=1640, big=t["cut3"][0], small=t["cut3"][1], cue="cut", s=0.85, out="k"),
               dict(kind="counter", x=869, y=1360, to=4.42, dec=2, pre="$", count=1.0, cue="k", col=MINT, size=120, pin=True,
                    label=t["lab3"], label_size=40),
               dict(kind="tag", x=540, y=1700, big=t["math"], small="", cue="k", delay=0.5, s=0.7)]),
        lines=L[3]),
     # 5 · Re-gancho: barrido al bote
     dict(scene="v4", p=dict(
        bg=[dict(src=A, z=(1.2, 1.45), c0=(0.6, 0.66), c1=(0.22, 0.66), shade=(1.3, 1.0))],
        heads=[dict(lines=t["h4"])],
        props=[]),
        lines=L[4]),
     # 6 · 02 La dulcería: zoom al bote; $8.30 se parte → $6.73
     dict(scene="v4", p=dict(chapter=t["ch5"],
        bg=[dict(src=A, z=(1.45, 1.52), c0=(0.22, 0.66), c1=(0.22, 0.68), shade=(1.3, 1.0))],
        heads=[dict(lines=t["h5"])],
        props=[dict(kind="counter", x=240, y=1400, to=8.30, dec=2, pre="$", count=0.8, col=WHITE, size=110, pin=True, out="cut"),
               dict(kind="tag", x=540, y=1640, big=t["cut5"][0], small=t["cut5"][1], cue="cut", s=0.85, out="k"),
               dict(kind="counter", x=240, y=1400, to=6.73, dec=2, pre="$", count=1.0, cue="k", col=MINT, size=120, pin=True,
                    label=t["lab5"], label_size=40),
               dict(kind="tag", x=540, y=1700, big=t["math"], small="", cue="k", delay=0.5, s=0.7)]),
        lines=L[5]),
     # 7 · Respuesta: dos puestos del banco (azul = boleto, rojo = dulcería) + moraleja
     dict(scene="v4", p=dict(
        bg=[dict(src=B, z=(1.0, 1.06), c0=(0.5, 0.45), shade=(0.6, 2.2))],
        heads=[dict(lines=t["h6"], top=BOT), dict(cue="mor", lines=t["mor"], top=BOT)],
        props=[dict(kind="tag", x=264, y=494, big=t["s6"][1], small=t["s6"][0], pin=True, s=0.95),
               dict(kind="tag", x=811, y=494, big=t["s6b"][1], small=t["s6b"][0], pin=True, s=0.95, delay=0.35),
               dict(kind="badge", x=730, y=760, txt=t["win"], col=GREEN, cue="mas", pin=True),
               dict(kind="tag", x=540, y=1100, big=t["pre6"], small="", cue="mas", delay=0.6, s=0.7, out="mor"),
               dict(kind="tag", x=540, y=1100, big=t["lect"], small="", cue="mor", delay=0.3, s=0.7)]),
        lines=L[6]),
     # 8 · Cierre + bucle: vuelve la dulcería y, al final, la pregunta del cuadro 0
     dict(scene="v4", p=dict(
        bg=[dict(src=A2, z=(1.08, 1.0), c0=(0.5, 0.5), c1=(0.5, 0.5), shade=(1.0, 1.0))],
        heads=[dict(lines=t["h7"], **HT), dict(cue="ask", delay=3.3, lines=t["h0"], **HT)],
        props=[MARQ,
               dict(kind="bubble", x=600, y=1640, txt=t["bub7"], who=t["who"], cue="ask", delay=0.3, out="loop"),
               dict(kind="badge", x=540, y=1810, txt=t["fol"], col=RED, cue="ask", delay=1.6),
               dict(keep, cue="ask", delay=3.3)]),
        lines=L[7]),
    ]


for L, t in T.items():
    S = dict(id="020_cinemark_palomitas", lang=t["lang"], lang_tag=t["tag"], voice=t["voice"], speed=t["speed"],
             brand=t["brand"], lexicon=t["lex"], v4=dict(series=t["series"], ep="#6", style="v5-2d-ia"),
             camera=dict(push=0.025, enter=0.06, punch=["q", "casi", "cut", "g", "mas"], shake=["casi", "g"]),
             music=dict(style="groove", bpm=100, gain=0.15, duck=0.6),
             sfx=[("q", "pop", 0.0), ("cut", "whoosh", 0.0), ("k", "cash", 0.6), ("g", "boom", 0.0), ("mas", "ding", 0.1),
                  ("mor", "pop", 0.2)],
             tail=3.6, card_dur=1.9, card_title=t["card"], sources_card=t["sources"], beats=beats(t))
    head = (f'"""{t["id_line"]}\n2D plano: A = dulcería de cine (banco/2d_dulceria_cine_noche.jpg, nueva 1 dic.), '
            f'B = dos puestos (banco/2d_puestos_rojo_azul.jpg).\nFuentes: Form 10-K 2025 de Cinemark (SEC EDGAR), '
            f're-verificado textual el 1 dic. 2026. Ver libro_de_afirmaciones.md."""\n')
    open(f"{G}/{L}.py", "w").write(head + "SPEC = " + pprint.pformat(S, width=120, sort_dicts=False) + "\n")
    print("ok", L)
