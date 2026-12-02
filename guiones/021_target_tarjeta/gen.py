"""Genera es.py y en.py del 021 (2D plano; A = caja de tienda con banquero detrás de la tarjeta, nueva 2 dic.)."""
import pprint
G = "/home/claude/asterisk-media/guiones/021_target_tarjeta"
I = G + "/img/"
LOGO = "/home/claude/asterisk-media/logos/target.png"
RED, GREEN, WHITE = (229, 9, 20), (40, 170, 90), (255, 255, 255)
CORAL, MINT = (232, 92, 74), (120, 235, 160)
A, A2 = I + "a_caja.jpg", I + "a_caja_alta.jpg"   # A2 = A con 412 px de pared arriba (en el cuadro)
# Puntos útiles en A (cuadro 1080x1920): panel (542, 475) ~845x134; tarjeta (595, 1123); banquero (710, 797); cajera (221, 1008)
# En A2 todo baja 412 px.
D = 412
CARD2 = dict(kind="logo", src=LOGO, x=600, y=1130 + D, w=300, h=170, pin=True, still=True, sfx=False)
PANEL2 = dict(kind="logo", src=LOGO, x=542, y=475 + D, w=420, h=110, pin=True, still=True, sfx=False)
CARD = dict(CARD2, y=1130)
PANEL = dict(PANEL2, y=475)

T = dict(
 es=dict(
  id_line="021 · El asterisco de Target (#7): la tarjeta que no es de Target — español (Con Asterisco).",
  lang="es-419", tag="ES", voice="em_santa", speed=1.12, brand="CON ASTERISCO",
  lex={"Target": "Tárguet", "TD": "te de"},
  series="EL ASTERISCO DE · TARGET", card="FUENTES",
  sources=["Form 10-K 2025 de Target Corporation (SEC): Note 2, Items 1 y 7", '"Nuestra cuenta / lectura": del canal',
           "No patrocinado"],
  h0=["ESA TARJETA", "[NO ES]", "DE TARGET"], disc=("5%", "DE DESCUENTO"),
  h1=["ES DE *UN BANCO*."], tdm=("TD", "PONE EL DINERO"), tgt=("TARGET", "LA PROMUEVE"),
  cnt_lab="PARTE DE LAS GANANCIAS · 2025", pstore=("≈$262 MIL", "POR TIENDA · NUESTRA CUENTA"), mill=" M",
  bub2="Comenta una empresa ↓", who="TÚ",
  h3=["¿CUÁNTO LE QUEDA", "DE CADA [DÓLAR]?"], q=("A TARGET LE QUEDA", "???"),
  ch4="02 · EL DÓLAR", h4=["DE CADA *$1*…"],
  cut1="−72.1¢ PRODUCTOS", cut2="−23.0¢ SUELDOS, TIENDAS Y MÁS", keep="LE QUEDAN", pre="ANTES DE INTERESES E IMPUESTOS",
  h5=["Y TU DESCUENTO…", "ERA DE *5*."], p5a=("5%", "TU DESCUENTO"), p5b=("4.9¢", "LE QUEDA A TARGET"), lect="NUESTRA LECTURA",
  mor=["EL DESCUENTO", "TIENE [DUEÑO]."],
  h7=["¿TU TARJETA", "DE QUÉ [BANCO] ES?"], bub7="Mi tarjeta de tienda es de ___", fol="+ SEGUIR · #8 MAÑANA",
  lines=[
   [dict(text="Esa tarjeta de crédito de Tárguet que te ahorra [#d] cinco por ciento…", pause=0.35),
    dict(text="[#n] no es de Tárguet.", pause=0.3), "[#b] Es de un banco."],
   ["El banco [#td] te de pone el dinero y es dueño de esas deudas.",
    "[#tg] Tárguet la promueve en la tienda… y se lleva parte de las ganancias:",
    "[#m] quinientos veintidós millones de dólares en 2025."],
   ["[#cta] Comenta una empresa y le buscamos su asterisco."],
   [dict(text="Pero lo raro no es la tarjeta…", pause=0.3), "[#g] es cuánto le queda a Tárguet de cada dólar."],
   ["Después de pagar los productos, [#c1] quedan veintisiete punto nueve centavos.",
    dict(text="Después de sueldos, tiendas y todo lo demás…", pause=0.3), "[#c2] cuatro punto nueve."],
   [dict(text="Y tu descuento…", pause=0.35), "[#cinco] era de cinco."],
   ["Así que, cuando te ofrezcan la tarjeta… [#mor] ya sabes quién pone el dinero."],
   ["[#ask] ¿Tu tarjeta de tienda de qué banco es?"],
  ]),
 en=dict(
  id_line="021 · The Asterisk of Target (#7): the card that isn't Target's — English (With an Asterisk).",
  lang="en-us", tag="EN", voice="af_heart", speed=1.05, brand="WITH AN ASTERISK", lex={},
  series="THE ASTERISK OF · TARGET", card="SOURCES",
  sources=["Target Corporation 2025 Form 10-K (SEC): Note 2, Items 1 & 7", '"Our math / our read": the channel\'s',
           "Not sponsored"],
  h0=["THAT CARD", "[ISN'T]", "TARGET'S"], disc=("5%", "OFF"),
  h1=["IT'S *A BANK'S*."], tdm=("TD", "PUTS UP THE MONEY"), tgt=("TARGET", "PUSHES IT"),
  cnt_lab="PROFIT SHARE · 2025", pstore=("≈$262K", "PER STORE · OUR MATH"), mill="M",
  bub2="Comment a company ↓", who="YOU",
  h3=["HOW MUCH OF EACH", "[DOLLAR] STAYS?"], q=("TARGET KEEPS", "???"),
  ch4="02 · THE DOLLAR", h4=["OF EVERY *$1*…"],
  cut1="−72.1¢ PRODUCTS", cut2="−23.0¢ WAGES, STORES & MORE", keep="LEFT", pre="BEFORE INTEREST & TAXES",
  h5=["AND YOUR DISCOUNT…", "WAS *5*."], p5a=("5%", "YOUR DISCOUNT"), p5b=("4.9¢", "TARGET KEEPS"), lect="OUR READ",
  mor=["THE DISCOUNT", "HAS AN [OWNER]."],
  h7=["WHICH [BANK]", "IS YOUR CARD?"], bub7="My store card is from ___", fol="+ FOLLOW · #8 TOMORROW",
  lines=[
   [dict(text="That Target credit card that saves you [#d] five percent…", pause=0.35),
    dict(text="[#n] isn't Target's.", pause=0.3), "[#b] It's a bank's."],
   ["[#td] T.D., the bank, puts up the money and owns the debt.",
    "[#tg] Target pushes the card in its stores… and gets a share of the profits:",
    "[#m] five hundred twenty-two million dollars in 2025."],
   ["[#cta] Comment a company and we'll find its asterisk."],
   [dict(text="But the weird part isn't the card…", pause=0.3), "[#g] it's how much Target keeps from every dollar."],
   ["After paying for the products, [#c1] twenty-seven point nine cents are left.",
    dict(text="After wages, stores and everything else…", pause=0.3), "[#c2] four point nine."],
   [dict(text="And your discount…", pause=0.35), "[#cinco] was five."],
   ["So next time they offer you the card… [#mor] you'll know who puts up the money."],
   ["[#ask] Which bank is behind your store card?"],
  ]))


def beats(t):
    L = t["lines"]
    q = dict(kind="tag", x=600, y=1430 + 0, big=t["q"][1], small=t["q"][0], pin=True, s=1.05)
    return [
     # 1 · Gancho: plano general (A2), logo real en la tarjeta gigante y en el panel de la entrada
     dict(scene="v4", p=dict(
        bg=[dict(src=A2, z=(1.0, 1.05), c0=(0.5, 0.52), c1=(0.52, 0.52), shade=(1.0, 1.0))],
        heads=[dict(lines=t["h0"])],
        props=[CARD2, PANEL2,
               dict(kind="badge", x=360, y=1290 + D, txt=t["disc"][0] + " " + t["disc"][1], col=RED, cue="d", pin=True)]),
        lines=L[0]),
     # 2 · Primer remate: zoom al banquero; TD / Target; contador $522 M
     dict(scene="v4", p=dict(
        bg=[dict(src=A, z=(1.25, 1.35), c0=(0.6, 0.48), c1=(0.55, 0.52), shade=(2.0, 1.1))],
        heads=[dict(lines=t["h1"])],
        props=[CARD,
               dict(kind="tag", x=760, y=770, big=t["tdm"][0], small=t["tdm"][1], cue="td", pin=True, s=0.9),
               dict(kind="tag", x=430, y=880, big=t["tgt"][0], small=t["tgt"][1], cue="tg", pin=True, s=0.9),
               dict(kind="counter", x=540, y=1560, to=522, dec=0, pre="$", suf=t["mill"], count=1.2, cue="m", col=WHITE,
                    size=170, label=t["cnt_lab"], label_size=40),
               dict(kind="tag", x=540, y=1760, big=t["pstore"][0], small=t["pstore"][1], cue="m", delay=1.6, s=0.7)]),
        lines=L[1]),
     # 3 · CTA: sigue el movimiento hacia la cajera y la clienta
     dict(scene="v4", p=dict(
        bg=[dict(src=A, z=(1.35, 1.42), c0=(0.5, 0.6), c1=(0.55, 0.62), shade=(1.8, 1.0))],
        heads=[dict(lines=t["h1"])],
        props=[CARD, dict(kind="bubble", x=560, y=1580, txt=t["bub2"], who=t["who"], delay=0.2)]),
        lines=L[2]),
     # 4 · Re-gancho: zoom out a la tarjeta con caja ???
     dict(scene="v4", p=dict(
        bg=[dict(src=A, z=(1.3, 1.12), c0=(0.55, 0.58), c1=(0.55, 0.56), shade=(1.8, 1.0))],
        heads=[dict(lines=t["h3"])],
        props=[CARD, dict(q, y=1330, cue="g")]),
        lines=L[3]),
     # 5 · 02 El dólar: 100 monedas = $1 que se apagan por etapas; contador $1.00 → 27.9¢ → 4.9¢
     dict(scene="v4", p=dict(chapter=t["ch4"],
        bg=[dict(src=A2, z=(1.0, 1.03), c0=(0.5, 0.5), shade=(2.4, 2.4))],
        heads=[dict(lines=t["h4"])],
        props=[dict(kind="coins", x=540, y=1010, n=100, cols=10, gap=66, size=56, stages=[("c1", 28), ("c2", 5)]),
               dict(kind="counter", x=540, y=1470, to=1.00, dec=2, pre="$", count=0.6, col=WHITE, size=130, out="c1"),
               dict(kind="counter", x=540, y=1470, to=27.9, dec=1, suf="¢", count=0.9, cue="c1", col=WHITE, size=130, out="c2"),
               dict(kind="counter", x=540, y=1470, to=4.9, dec=1, suf="¢", count=0.9, cue="c2", col=MINT, size=150, label=t["keep"], label_size=40, label_col=MINT),
               dict(kind="badge", x=540, y=1640, txt=t["cut1"], col=CORAL, cue="c1", out="c2"),
               dict(kind="badge", x=540, y=1640, txt=t["cut2"], col=CORAL, cue="c2"),
               dict(kind="tag", x=540, y=1770, big=t["pre"], small="", cue="c2", delay=1.0, s=0.6)]),
        lines=L[4]),
     # 6 · Golpe: dos píldoras sobre la tarjeta
     dict(scene="v4", p=dict(
        bg=[dict(src=A, z=(1.15, 1.2), c0=(0.55, 0.58), shade=(2.0, 1.3))],
        heads=[dict(lines=t["h5"])],
        props=[dict(kind="tag", x=330, y=1300, big=t["p5a"][0], small=t["p5a"][1], cue="cinco", s=1.0),
               dict(kind="tag", x=760, y=1300, big=t["p5b"][0], small=t["p5b"][1], cue="cinco", delay=0.3, s=1.0),
               dict(kind="tag", x=540, y=1520, big=t["lect"], small="", cue="cinco", delay=0.7, s=0.65)]),
        lines=L[5]),
     # 7 · Moraleja + vuelta a ti: plano general bajo, titular abajo
     dict(scene="v4", p=dict(
        bg=[dict(src=A, z=(1.12, 1.04), c0=(0.5, 0.45), shade=(0.6, 2.2))],
        heads=[dict(lines=t["h1"], top=1470), dict(cue="mor", lines=t["mor"], top=1470)],
        props=[CARD, PANEL,
               dict(kind="tag", x=540, y=1380, big=t["lect"], small="", cue="mor", delay=0.4, s=0.65)]),
        lines=L[6]),
     # 8 · Pregunta + bucle: vuelve el cuadro 0
     dict(scene="v4", p=dict(
        bg=[dict(src=A2, z=(1.08, 1.0), c0=(0.52, 0.52), c1=(0.5, 0.52), shade=(1.0, 1.0))],
        heads=[dict(lines=t["h7"]), dict(cue="ask", delay=3.2, lines=t["h0"])],
        props=[CARD2, PANEL2,
               dict(kind="bubble", x=560, y=1650, txt=t["bub7"], who=t["who"], cue="ask", delay=0.3, out="ask", type=1.2),
               dict(kind="badge", x=540, y=1810, txt=t["fol"], col=RED, cue="ask", delay=1.6)]),
        lines=L[7]),
    ]


for L, t in T.items():
    S = dict(id="021_target_tarjeta", lang=t["lang"], lang_tag=t["tag"], voice=t["voice"], speed=t["speed"],
             brand=t["brand"], lexicon=t["lex"], v4=dict(series=t["series"], ep="#7", style="v5-2d-ia"),
             camera=dict(push=0.025, enter=0.06, punch=["n", "m", "g", "c2", "cinco"], shake=["n", "cinco"]),
             music=dict(style="groove", bpm=100, gain=0.15, duck=0.6),
             sfx=[("n", "boom", 0.0), ("b", "pop", 0.0), ("g", "whoosh", 0.0), ("c1", "whoosh", 0.0), ("c2", "whoosh", 0.0),
                  ("cinco", "boom", 0.0), ("mor", "pop", 0.2)],
             tail=3.6, card_dur=1.9, card_title=t["card"], sources_card=t["sources"], beats=beats(t))
    head = (f'"""{t["id_line"]}\n2D plano: A = caja de tienda con banquero (banco/2d_caja_tienda_tarjeta_banquero.jpg, nueva 2 dic.).\n'
            f'Fuentes: Form 10-K 2025 de Target (SEC EDGAR), re-verificado textual el 2 dic. 2026. Ver libro_de_afirmaciones.md."""\n')
    open(f"{G}/{L}.py", "w").write(head + "SPEC = " + pprint.pformat(S, width=120, sort_dicts=False) + "\n")
    print("ok", L)
