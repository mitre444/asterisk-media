"""Genera es.py y en.py del 019 (2D plano, imágenes A = fila del gym, C = anzuelo) con el mismo plan visual."""
import pprint
G = "/home/claude/asterisk-media/guiones/019_planetfitness_anzuelo"
I = G + "/img/"
LOGO = "/home/claude/asterisk-media/logos/planet-fitness.png"
RED, PURPLE, INK = (229, 9, 20), (98, 38, 160), (20, 20, 30)
BOT = 1470

T = dict(
 es=dict(
  id_line="019 · El asterisco de Planet Fitness (#5): cuesta $15… ¿por qué pagas $25? — español (Con Asterisco).",
  lang="es-419", tag="ES", voice="em_santa", speed=1.12, brand="CON ASTERISCO",
  lex={"Planet Fitness": "Plánet Fítnes", "Black Card": "Black Card"},
  series="EL ASTERISCO DE · PLANET FITNESS", card="FUENTES",
  sources=["Form 10-K 2025 de Planet Fitness, Inc. (SEC)", '"Nuestra lectura / cuenta": del canal', "No patrocinado"],
  h0=["CUESTA $15… ¿POR QUÉ", "PAGAS [$25]?"],
  h1=["[2 DE CADA 3]", "PAGAN LA *BLACK*."], tag1=("BLACK CARD", "$24.99 AL MES · SOCIOS NUEVOS"), lab1="CON BLACK CARD",
  h2=["ANTES DE LA", "*RESPUESTA*…"], bub2="Comenta una empresa ↓", who="TÚ",
  ch3="01 · EL ANZUELO", h3=["$15 = EL", "[ANZUELO]."], h3b=["$24.99: TODAS", "LAS *SUCURSALES*."], lect="NUESTRA LECTURA",
  ch4="02 · NI LA DE 15", h4=["Y AHORA", "VIENE LO *RARO*."], h4b=["LA DE $15", "SALE EN [~$19]."],
  tag4=("+ $49 AL AÑO", "NUESTRA CUENTA: ($15×12 + $49) ÷ 12"), lab4="AL MES",
  ch5="LA CONFESIÓN", h5=["\"UNA PARTE DE NUESTROS", "SOCIOS NO USA NUESTROS", "CLUBES [CON REGULARIDAD]\""],
  tag5=("10-K 2025", "PLANET FITNESS · ITEM 1A · TRADUCCIÓN"),
  h5b=["¿$15 O $25?", "¿CUÁNTAS VECES", "*FUISTE*?"], bub5="Sé honesto ↓", fol="+ SEGUIR · #6 MAÑANA",
  lines=[
   [dict(text="Si la membresía de tu gimnasio cuesta quince…", pause=0.35), "[#p25] ¿por qué terminas pagando veinticinco?"],
   ["[#n] No eres el único: en Planet Fitness, dos de cada tres socios pagan la Black Card, de veinticinco."],
   ["Antes de la respuesta: comenta qué empresa investigamos."],
   ["[#bait] Nuestra lectura: los quince son el anzuelo. Te hacen entrar…", "[#all] y la de veinticinco te abre todas sus sucursales."],
   ["[#raro] Y ahora viene lo raro: aunque te quedes en la de quince… no pagas quince.",
    "[#m19] Con la cuota anual de cuarenta y nueve, nuestra cuenta da unos diecinueve al mes."],
   ["[#conf] Y en su propio reporte lo admiten: una parte de sus socios no va seguido.",
    "[#ask] Sé honesto: ¿pagas quince o veinticinco… y cuántas veces fuiste este mes?", "[#fol] Síguenos."],
  ]),
 en=dict(
  id_line="019 · The Asterisk of Planet Fitness (#5): it's $15… so why do you pay $25? — English (With an Asterisk).",
  lang="en-us", tag="EN", voice="af_heart", speed=1.05, brand="WITH AN ASTERISK", lex={},
  series="THE ASTERISK OF · PLANET FITNESS", card="SOURCES",
  sources=["Planet Fitness, Inc. Form 10-K, fiscal 2025 (SEC)", '"Our read / math": the channel\'s', "Not sponsored"],
  h0=["IT'S $15… SO WHY", "DO YOU PAY [$25]?"],
  h1=["[2 OUT OF 3]", "PAY FOR *BLACK*."], tag1=("BLACK CARD", "$24.99 A MONTH · NEW MEMBERS"), lab1="ON BLACK CARD",
  h2=["BEFORE THE", "*ANSWER*…"], bub2="Comment a company ↓", who="YOU",
  ch3="01 · THE BAIT", h3=["$15 = THE", "[BAIT]."], h3b=["$24.99: EVERY", "*CLUB*."], lect="OUR READ",
  ch4="02 · NOT EVEN $15", h4=["NOW HERE'S", "THE *WEIRD* PART."], h4b=["THE $15 ONE", "RUNS [~$19]."],
  tag4=("+ $49 A YEAR", "OUR MATH: ($15×12 + $49) ÷ 12"), lab4="A MONTH",
  ch5="THE CONFESSION", h5=["\"A PORTION OF OUR", "MEMBER BASE DOES NOT", "[REGULARLY USE OUR CLUBS]\""],
  tag5=("2025 10-K", "PLANET FITNESS · ITEM 1A"),
  h5b=["$15 OR $25?", "HOW MANY TIMES", "DID YOU *GO*?"], bub5="Be honest ↓", fol="+ FOLLOW · #6 TOMORROW",
  lines=[
   [dict(text="If your gym membership costs fifteen dollars…", pause=0.35), "[#p25] why do you end up paying twenty-five?"],
   ["[#n] You're not alone: at Planet Fitness, two out of three members pay for the twenty-five-dollar Black Card."],
   ["Before the answer: comment a company we should dig into."],
   ["[#bait] Our read: the fifteen is the bait. It gets you in…", "[#all] and the twenty-five unlocks every club."],
   ["[#raro] And here's the weird part: even if you stay at fifteen… you don't pay fifteen.",
    "[#m19] With the forty-nine dollar annual fee, our math says about nineteen a month."],
   ["[#conf] And their own report admits it: a portion of their members don't regularly use the clubs.",
    "[#ask] Be honest: fifteen or twenty-five… and how many times did you go this month?", "[#fol] Follow for more."],
  ]))


def beats(t):
    L = t["lines"]
    return [
     # 1 · Gancho: anzuelo, etiqueta $15 en la tarjeta que cambia a $24.99 con caja registradora
     dict(scene="v4", p=dict(
        bg=[dict(src=I + "c_anzuelo.jpg", z=(1.0, 1.10), c0=(0.5, 0.42), c1=(0.5, 0.40), shade=(1.25, 1.0))],
        heads=[dict(lines=t["h0"])],
        props=[dict(kind="tag", x=530, y=730, big="$15", small="", pin=True, s=1.25, out="p25"),
               dict(kind="tag", x=530, y=730, big="$24.99", small="", pin=True, s=1.25, cue="p25")]),
        lines=L[0]),
     # 2 · Primer remate: fila gigante, logo real en la fachada, contador 66.5%
     dict(scene="v4", p=dict(
        bg=[dict(src=I + "a_fila.jpg", z=(1.0, 1.05), c0=(0.5, 0.40), shade=(0.6, 2.2))],
        heads=[dict(lines=t["h1"], top=BOT)],
        props=[dict(kind="logo", src=LOGO, x=540, y=490, w=500, h=170, pin=True, still=True),
               dict(kind="counter", x=560, y=1060, to=66.5, dec=1, suf="%", count=1.4, cue="n", col=(255, 255, 255), size=180,
                    label=t["lab1"], label_size=54),
               dict(kind="tag", x=300, y=780, big=t["tag1"][0], small=t["tag1"][1], cue="n", delay=0.6, s=0.8)]),
        lines=L[1]),
     # 3 · CTA: de cerca a la fila
     dict(scene="v4", p=dict(
        bg=[dict(src=I + "a_fila.jpg", z=(1.35, 1.42), c0=(0.35, 0.74), c1=(0.38, 0.72), shade=(1.3, 1.0))],
        heads=[dict(lines=t["h2"])],
        props=[dict(kind="bubble", x=560, y=1560, txt=t["bub2"], who=t["who"], delay=0.3)]),
        lines=L[2]),
     # 4 · 01 El anzuelo: de cerca al que se cuelga
     dict(scene="v4", p=dict(chapter=t["ch3"],
        bg=[dict(src=I + "c_anzuelo.jpg", z=(1.28, 1.36), c0=(0.5, 0.52), c1=(0.5, 0.48), shade=(1.3, 1.0))],
        heads=[dict(cue="bait", lines=t["h3"]), dict(cue="all", lines=t["h3b"])],
        props=[dict(kind="tag", x=540, y=1700, big=t["lect"], small="", cue="bait", delay=0.3, s=0.75)]),
        lines=L[3]),
     # 5 · 02 Ni la de 15: la fachada con el logo, contador $19
     dict(scene="v4", p=dict(chapter=t["ch4"],
        bg=[dict(src=I + "a_fila.jpg", z=(1.22, 1.30), c0=(0.5, 0.34), c1=(0.5, 0.36), shade=(0.6, 2.2))],
        heads=[dict(cue="raro", lines=t["h4"], top=BOT), dict(cue="m19", lines=t["h4b"], top=BOT)],
        props=[dict(kind="logo", src=LOGO, x=540, y=490, w=500, h=170, pin=True, still=True),
               dict(kind="counter", x=540, y=930, to=19.08, dec=2, pre="$", count=1.3, cue="m19", col=(255, 255, 255), size=170,
                    label=t["lab4"], label_size=54),
               dict(kind="tag", x=540, y=1250, big=t["tag4"][0], small=t["tag4"][1], cue="m19", delay=0.5, s=0.8)]),
        lines=L[4]),
     # 6 · La confesión: cita del 10-K y cierre
     dict(scene="v4", p=dict(chapter=t["ch5"],
        bg=[dict(src=I + "a_fila.jpg", z=(1.12, 1.0), c0=(0.5, 0.5), shade=(1.6, 1.2))],
        heads=[dict(cue="conf", lines=t["h5"]), dict(cue="ask", lines=t["h5b"])],
        props=[dict(kind="tag", x=540, y=1050, big=t["tag5"][0], small=t["tag5"][1], cue="conf", delay=0.4, s=0.8, out="ask"),
               dict(kind="bubble", x=600, y=1640, txt=t["bub5"], who=t["who"], cue="ask", delay=0.3),
               dict(kind="badge", x=540, y=1810, txt=t["fol"], col=RED, cue="fol")]),
        lines=L[5]),
    ]


for L, t in T.items():
    S = dict(id="019_planetfitness_anzuelo", lang=t["lang"], lang_tag=t["tag"], voice=t["voice"], speed=t["speed"],
             brand=t["brand"], lexicon=t["lex"], v4=dict(series=t["series"], ep="#5", style="v5-2d-ia"),
             camera=dict(push=0.025, enter=0.06, punch=["p25", "n", "raro", "m19", "conf"], shake=["p25", "raro"]),
             music=dict(style="groove", bpm=100, gain=0.15, duck=0.6),
             sfx=[("p25", "cash", 0.0), ("n", "pop", 0.1), ("m19", "cash", 0.1), ("conf", "thump", 0.2)],
             tail=2.5, card_dur=1.9, card_title=t["card"], sources_card=t["sources"], beats=beats(t))
    head = f'"""{t["id_line"]}\n2D plano: A = fila del gym (banco/2d_gimnasio_fila_estacionamiento.jpg), C = anzuelo (banco/2d_anzuelo_gigante_gym.jpg).\nFuentes: Form 10-K 2025 de Planet Fitness (SEC EDGAR), verificado el 28 nov. 2026. Ver libro_de_afirmaciones.md."""\n'
    open(f"{G}/{L}.py", "w").write(head + "SPEC = " + pprint.pformat(S, width=120, sort_dicts=False) + "\n")
    print("ok", L)
