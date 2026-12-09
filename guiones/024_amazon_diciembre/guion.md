# 024 · El asterisco de Amazon (#10): caja llena, no toda suya (el asterisco de diciembre)

**Actualización mié. 9 dic. 2026 (~8:30 ET, tarea "producción: guion"):** no se escribió guion nuevo. Metricool 9 dic.: nada en EN ni ES. No hay reporte de investigación del 9 dic. en 04 (el último es del 8). El #024 y el #023 siguen sin sí; escribir un tercero solo alargaría la cola. Re-lectura en EDGAR: **falló por cuarto día** (PROVENANCE_REQUIRED, el permiso de lectura web de sec.gov sigue sin contestar). Guion sin cambios; se le reenvió a Mitre.

**Estado:** v1 (mar. 8 dic. 2026, ~8:35 ET, tarea "producción: guion"). **Esperando el sí de Mitre.** Metricool 8 dic.: nada programado en EN ni ES.
**Candidato:** el recomendado de 04 (8 dic.): "Amazon de diciembre, justo después de McDonald's" (A14 subió a 🟢 hoy y la ventana se cierra en ~2 semanas). Amazon se usó en el #002 (16 nov., otro ángulo, antes del formato actual): se repite con razón. **El #023 McDonald's sigue listo en cola** (guion del 6 dic., sin sí en 2 días): Mitre elige cuál sale hoy; el otro queda para mañana.
**Número de serie:** "#10" si McDonald's (#9) sale antes; si Amazon sale primero, Amazon es #9 y McDonald's #10 (producción lo ajusta).
**Cifras:** ❌ **la re-lectura de esta sesión en EDGAR falló otra vez** (lectura web de sec.gov: PROVENANCE_REQUIRED, permiso sin contestar; terminal sin acceso). Todas las cifras y citas vienen de la lectura de la tarea de investigación **de hoy, 8 dic. ~6:55 ET** en EDGAR HTML (doc 04). **No se renderiza sin releerlas** (Mitre aprueba el permiso en la sesión o decide que basta la lectura de las 6:55). Ver `libro_de_afirmaciones.md`.
**Lo que se cambió respecto a 04 por no poder releer:** el gancho NO dice "más dinero en caja que nunca" (la frase completa del Item 1A no se leyó entera). Dice "una montaña de dinero en caja", que se sostiene con el balance.

**Columna vertebral:**
1. Cada diciembre le compras regalos a Amazon, y cierra el año con una montaña de dinero en caja… y aun así le debe más a quienes le venden.
2. Al cerrar 2025: $86,810 M en efectivo contra $121,909 M de cuentas por pagar.
3. Por qué diciembre: su reporte dice que vende más en el cuarto trimestre, y que por las compras de inventario al 31 de diciembre suben sus cuentas por pagar.
4. Re-gancho de pista (C2): lo raro no es la caja llena, es la fila de al lado.
5. La fila: lo que debe a proveedores subió ~29% en un año (nuestra cuenta).
6. Moraleja: caja llena, no toda suya (nuestra lectura). Pregunta de temporada + bucle.

- **Duración estimada** (~2.45 palabras/s EN, ~2.53 ES, + pausas + tarjeta 1.8 s): ES **~118 palabras ≈ 47–49 s** · EN **~117 palabras ≈ 48–50 s**. Cerca del techo: si la vista previa pasa de 50 s, se corta la frase 4 (segunda mitad), no la velocidad.
- **Ancla ES:** la misma marca (México y hispanos en EE. UU. compran en Amazon). No se dan cifras por país.
- **Lexicón:** EN "A.W.S." no aparece. ES "Amazon" → "ámazon" en el spec si em_santa lo lee raro.

## Identidad y experimento
- **Se conserva (03 · Identidad):** serie "El asterisco de · Amazon" con barra; 2D plano; fuentes primarias + "nuestra cuenta / nuestra lectura"; logo real `logos/amazon.png` en las cajas de regalo de la banda y `logos/amazon_a.png` en la puerta de la bóveda; gancho hablado en 2.ª persona.
- **Se experimenta:**
  - **Plantilla de gancho de temporada (A14 🟢)**: "Cada diciembre le compras regalos a…" + giro. Distinta de A7 "mismo logo, otro dueño" (#023) y de cifra + caja "¿¢?" (#022).
  - **Calendario de hojas** del motor que arranca hojas hasta "31 DIC" en el cuadro 0 (D2 nuevo; american.record).
  - **Dos pilas que compiten**: "EN CAJA" contra "LE DEBE A PROVEEDORES", la segunda más alta (D2).
  - **Re-gancho de pista (C2 🟢)**: "lo raro no es la caja llena… es la fila de al lado".
  - **Letrero que se voltea** sobre la fila de proveedores: "FELIZ NAVIDAD" → "+29% EN UN AÑO" (D2, american.record). Necesita un `kind` nuevo en el motor o dos tags con corte (se resuelve en producción con lo que exista).
  - Escenario nuevo: almacén nevado de noche con bóveda y fila de proveedores (paleta azul noche + dorado; el #022 fue planta verde de día, el #023 restaurante naranja de tarde).
  - Cierre: pregunta de temporada (no la local de dos niveles del #023, para no repetir).
- **Virales de referencia (método, no guion):** american.record (TT, 5.7x: diciembre como gancho, letrero que se voltea) · viralintelligence1337 (IG, 34.0x: la cuenta con fecha) · opecounparre (TT, 51.4x: "primera pista / segunda pista").

---

## Guion ES (Con Asterisco · em_santa ~1.12)
| # | Escena | Línea hablada | Titulares / en pantalla |
|---|---|---|---|
| 1 | Gancho (0–7 s) | "Cada diciembre le compras regalos a Amazon… *(pausa)* y cierra el año con una montaña de dinero en caja. *(pausa)* Y aun así… le debe todavía más a quienes le venden." | Cuadro 0: **31 DE DICIEMBRE / CAJA [LLENA]… / ¿DE QUIÉN?** · calendario del motor que arranca hojas hasta "31 DIC" · `amazon.png` en las cajas de la banda |
| 2 | Primer remate (7–14 s) | "Al cerrar 2025: casi ochenta y siete mil millones de dólares en efectivo… *(pausa)* y casi ciento veintidós mil millones de deuda con proveedores." | zoom a la bóveda: contador blanco **EN CAJA $86,810 M** → zoom a la fila: contador blanco **LE DEBE A PROVEEDORES $121,909 M** (pila más alta) · badge chico "BALANCE 31 DIC 2025" |
| 3 | CTA (14–17 s) | "Comenta una empresa y le buscamos su asterisco." | burbuja **Comenta una empresa y le buscamos su asterisco*** |
| 4 | 01 · POR QUÉ DICIEMBRE (17–25 s) | "Su propio reporte lo dice: vende más en el último trimestre. Y por las compras de mercancía, al 31 de diciembre suele deber más." | titular **01 · POR QUÉ [DICIEMBRE]** · zoom a la banda de regalos · tag "SU TRIMESTRE MÁS FUERTE" · tag "MÁS COMPRAS DE INVENTARIO" |
| 5 | Re-gancho C2 (25–29 s) | "Pero lo raro no es la caja llena… *(pausa)* es la fila de al lado." | paneo de la bóveda a la fila de proveedores |
| 6 | 02 · LA FILA (29–35 s) | "En un año, lo que les debe subió casi treinta por ciento." | titular **02 · LA [FILA]** · letrero sobre la fila "FELIZ NAVIDAD" se voltea a **+29% EN UN AÑO** · tag chico "$94,363 M → $121,909 M" · "NUESTRA CUENTA" |
| 7 | Moraleja (35–38 s) | "Caja llena… *(pausa)* pero no toda suya." | píldora **CAJA LLENA. NO TODA SUYA.** + "NUESTRA LECTURA" |
| 8 | Pregunta + bucle (38–47 s) | "¿Cuántos de tus regalos de este año vienen de Amazon?" | caja de comentario "Este año pedí ___ regalos por Amazon" · "Sígueme para el próximo asterisco" · último cuadro = cuadro 0 · tarjeta de fuentes 1.8 s |

## Guion EN (With an Asterisk · af_heart 1.05)
| # | Escena | Línea hablada | Titulares / en pantalla |
|---|---|---|---|
| 1 | Hook (0–7 s) | "Every December, you buy gifts from Amazon… *(beat)* and it ends the year sitting on a mountain of cash. *(beat)* And yet… it owes its suppliers even more." | Frame 0: **DECEMBER 31 / A [FULL] VAULT… / WHOSE?** · tear-off calendar to "DEC 31" · `amazon.png` on the gift boxes |
| 2 | First punch (7–14 s) | "End of 2025: about eighty-seven billion dollars in cash… *(beat)* and almost a hundred twenty-two billion owed to suppliers." | white counter **CASH $86,810M** → white counter **OWED TO SUPPLIERS $121,909M** (taller pile) · small badge "BALANCE SHEET DEC 31, 2025" |
| 3 | CTA (14–17 s) | "Comment a company and we'll find its asterisk." | bubble **Comment a company and we'll find its asterisk*** |
| 4 | 01 · WHY DECEMBER (17–25 s) | "Its own report says it: it sells more in the fourth quarter. And because of inventory purchases, by December thirty-first it usually owes more." | **01 · WHY [DECEMBER]** · tags "ITS BIGGEST QUARTER" + "MORE INVENTORY BUYING" |
| 5 | Re-hook C2 (25–29 s) | "But the weird part isn't the full vault… *(beat)* it's the line next to it." | pan from vault to the suppliers' line |
| 6 | 02 · THE LINE (29–35 s) | "In one year, what it owes them jumped almost thirty percent." | **02 · THE [LINE]** · sign "HAPPY HOLIDAYS" flips to **+29% IN ONE YEAR** · small tag "$94,363M → $121,909M" · "OUR MATH" |
| 7 | Moral (35–38 s) | "Full vault… *(beat)* not all theirs." | pill **FULL VAULT. NOT ALL THEIRS.** + "OUR READ" |
| 8 | Question + loop (38–47 s) | "How many of your gifts this year are coming from Amazon?" | comment box "Amazon gifts this year: ___" · "Follow for the next asterisk" · last frame = frame 0 · sources card 1.8 s |

---

## Plan de escenas (imágenes)
**Tope semanal (lun. 7 – dom. 13 dic.): 0 de 4 usadas.** Este guion pide **1 nueva (C)** → 1 de 4. Si también se produce McDonald's esta semana (1 nueva), 2 de 4. Dentro del tope: no hace falta propuesta.

| Escena | Imagen | Encuadre / cámara | Logo y capas |
|---|---|---|---|
| 1 Gancho | **NUEVA C** (almacén nevado de noche) | plano general, z 1.00→1.06, c (0.5, 0.60); titular de 3 líneas sobre cielo nocturno (lo importante en y≥760; si no, copia "alta" como en 020–022) | `amazon.png` pin a 2–3 cajas de regalo de la banda (w ~120); calendario del motor arriba a la derecha bajo el titular, o en x 420–760 |
| 2 Primer remate | C | zoom a la bóveda z 1.3 (contador EN CAJA) → paneo a la fila z 1.3 (contador más alto) | `amazon_a.png` en la puerta de la bóveda; contadores blancos con sombra (no de color sobre la multitud, 06) |
| 3 CTA | C | sigue el paneo | burbuja |
| 4 Por qué diciembre | C | zoom a la banda de regalos y las camionetas, z 1.25, shade 1.4 | tags en x 420–760 |
| 5 Re-gancho | C | paneo bóveda → fila, z 1.2 | — |
| 6 La fila | C | zoom a la fila de proveedores con papeles en blanco, z 1.35 | letrero que se voltea (tag A → tag B por cue) sobre la fila; tag chico con las dos cifras |
| 7 Moraleja | C, zoom out z 1.15→1.0 | — | píldora moraleja (píldora, no rojo sobre cielo azul: 06) |
| 8 Pregunta + bucle | C = cuadro 0 | igual al cuadro 0 | caja de comentario; titular del gancho de vuelta |

**Prompt de la imagen nueva C** (prompt base de 06 + lecciones del 1–4 dic.):
"Same flat 2D vector cartoon style as the reference (bold black outlines, bright limited palette). Vertical 9:16. A huge warehouse at night in winter with snow on the roof, a conveyor belt of wrapped gift boxes flowing out to delivery vans, and in the foreground a giant open bank vault overflowing with cash while a long line of suppliers in work clothes waits beside it holding blank papers. Nothing above the middle of the image except plain night sky. Keep the TOP THIRD as empty plain night sky for a headline. No text, no letters, no logos anywhere."
`referenceImages`: imagen de referencia de estilo de 06 (dos puestos). Reutilizable (→ `banco/2d_almacen_nevado_boveda_proveedores.jpg`): diciembre y temporada alta de cualquier tienda, inventario, proveedores, deudas, "el dinero no es todo suyo".

**Riesgo de encuadre:** la bóveda y la fila están juntas en primer plano; si la imagen las separa poco, el paneo de la escena 5 no se nota. En la vista previa, si no se lee la "fila de al lado", se usa un zoom más fuerte (z 1.5) en cada una.

**Comparación con #022/#023 (para el sheet):** #022 planta verde de día, organigrama y ecuación; #023 (si sale antes) restaurante naranja de tarde y fila de 10 logos sobre fondo liso. Aquí: noche azul con nieve, dos contadores-pila, calendario y letrero que se voltea. Si el sheet se parece por estructura (gancho con contador + caja), se cambia.

## Descripción (borrador)
ES: "🎁 Cada diciembre le compras regalos a Amazon… y cierra el año con una montaña de dinero en caja. Pero le debe todavía más a quienes le venden. ¿Cuántos de tus regalos de este año vienen de Amazon? 👇 Comenta una empresa y le buscamos su asterisco*. Fuentes: Amazon.com, Inc., Form 10-K 2025 (SEC): Consolidated Balance Sheets (efectivo y equivalentes $86,810 M; cuentas por pagar $121,909 M al 31 dic. 2025; $94,363 M al 31 dic. 2024); Item 1, Seasonality; Item 1A, Risk Factors. Nuestra cuenta: cuentas por pagar +29.2% en un año. No patrocinado. #ConAsterisco #Amazon #Navidad #Negocios #Finanzas"
EN: "🎁 Every December you buy gifts from Amazon… and it ends the year on a mountain of cash. But it owes its suppliers even more. How many of your gifts this year are from Amazon? 👇 Comment a company and we'll find its asterisk*. Sources: Amazon.com, Inc., Form 10-K FY2025 (SEC): Consolidated Balance Sheets (cash and cash equivalents $86,810M; accounts payable $121,909M at Dec 31, 2025; $94,363M at Dec 31, 2024); Item 1, Seasonality; Item 1A, Risk Factors. Our math: accounts payable +29.2% in one year. Not sponsored. #WithAnAsterisk #Amazon #Holidays #Business #Finance"
