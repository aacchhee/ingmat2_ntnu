I oppgave 1–3 erstatter du `pass` med egen kode. Bruk `return` for å gi tilbake svaret. I oppgave 4 og 5 endrer du startkoden. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Tilbud på alle ressursene

I fane 7.1 vil en annen bedrift leie alle de 120 kasseplassene til $u$ kr per plass og kjøpe hele plastlageret på 1800 kg til $v$ kr per kg. Fullfør `tilbud(u, v)` så den returnerer hva hele tilbudet er verdt i kroner, som et tall. Returner $120u+1800v$. For eksempel skal `tilbud(15, 0.5)` gi $120\cdot 15+1800\cdot 0{,}5=2700$.

```{.py-exercise}
#| label: optimisation-dual-offer-total
#| caption: Tilbud på alle ressursene
#| task: "I fane 7.1 vil en annen bedrift leie alle de 120 kasseplassene til u kr per plass og kjøpe hele plastlageret på 1800 kg til v kr per kg. Fullfør tilbud(u, v) så den returnerer hva hele tilbudet er verdt i kroner, som et tall. Returner 120*u + 1800*v. For eksempel skal tilbud(15, 0.5) gi 120*15 + 1800*0,5 = 2700."
def tilbud(u, v):
    # Gang hver pris med hele mengden og legg sammen.
    pass

## TESTS ##
assert (lambda r: isinstance(r, __import__("numbers").Real) and not isinstance(r, bool) and abs(r - (2700)) < 1e-8)(tilbud(15, 0.5)), "Gang hver pris med hele mengden og legg sammen: 120 plasser til 15 kr og 1800 kg plast til 0,50 kr gir 1800 + 900 = 2700 kr."
assert (lambda r: isinstance(r, __import__("numbers").Real) and not isinstance(r, bool) and abs(r - (120)) < 1e-8)(tilbud(1, 0)), "`tilbud(1, 0)` skal gi 120. Når plasten er gratis, betaler du bare for de 120 plassene."
assert (lambda r: isinstance(r, __import__("numbers").Real) and not isinstance(r, bool) and abs(r - (1800)) < 1e-8)(tilbud(0, 1)), "`tilbud(0, 1)` skal gi 1800. Gang kiloprisen med hele lageret på 1800 kg."
assert (lambda r: isinstance(r, __import__("numbers").Real) and not isinstance(r, bool) and abs(r - (2625)) < 1e-8)(tilbud(12.5, 0.625)), "`tilbud(12.5, 0.625)` skal gi 2625, like mye som den største inntekten i fane 7.2."

## RIGHT ##
def tilbud(u, v):
    return 120*u + 1800*v

## WRONG ##
def tilbud(u, v):
    return 1800*u + 120*v
```
#### 2. Er prisene tillatt?

Et pristilbud gir bare en øvre grense hvis ingen pris er negativ og prisene dekker begge kassetypene, som i fane 7.1 og 7.2. Fullfør `priser(u, v)` så den returnerer `True` når prisene er tillatt, og ellers `False`. Prisene er tillatt når alle fire kravene gjelder: $u\ge 0$, $v\ge 0$, $u+20v\ge 25$ for ølglass og $u+12v\ge 20$ for champagneglass. Sjekk hvert krav for seg og koble dem med `and`. Det holder ikke å se på hele tilbudet $120u+1800v$. Et tilbud kan være stort til sammen og likevel ikke dekke én av kassetypene. For eksempel skal `priser(12.5, 0.625)` gi `True`, fordi $12{,}5+20\cdot 0{,}625=25$ og $12{,}5+12\cdot 0{,}625=20$. Likhet er tillatt.

```{.py-exercise}
#| label: optimisation-dual-feasible-prices
#| caption: Er prisene tillatt?
#| task: "Et pristilbud gir bare en øvre grense hvis ingen pris er negativ og prisene dekker begge kassetypene, som i fane 7.1 og 7.2. Fullfør priser(u, v) så den returnerer True når prisene er tillatt, og ellers False. Prisene er tillatt når alle fire kravene gjelder: u >= 0, v >= 0, u + 20*v >= 25 for ølglass og u + 12*v >= 20 for champagneglass. Sjekk hvert krav for seg og koble dem med and. Det holder ikke å se på hele tilbudet 120*u + 1800*v. Et tilbud kan være stort til sammen og likevel ikke dekke én av kassetypene. For eksempel skal priser(12.5, 0.625) gi True, fordi 12,5 + 20*0,625 = 25 og 12,5 + 12*0,625 = 20. Likhet er tillatt."
def priser(u, v):
    # Sjekk at begge prisene er minst null.
    # Sjekk priskravet for ølglass og priskravet for champagneglass.
    # Returner True bare når alle kravene gjelder.
    pass

## TESTS ##
assert (lambda r: (isinstance(r, bool) or (getattr(r, "ndim", None) == 0 and getattr(r.dtype, "kind", None) == "b" and not hasattr(r, "__len__"))) and bool(r) is True)(priser(12.5, 0.625)), "Med prisene fra fane 7.2 er ressursene til én kasse verdt akkurat 25 og 20 kr, like mye som inntektene. Likhet er tillatt, så `priser(12.5, 0.625)` skal gi True."
assert all((lambda r: (isinstance(r, bool) or (getattr(r, "ndim", None) == 0 and getattr(r.dtype, "kind", None) == "b" and not hasattr(r, "__len__"))) and bool(r) is False)(priser(a, b)) for a, b in [(5, 1), (20, 0.2), (-1, 2)]), "`priser(5, 1)`, `priser(20, 0.2)` og `priser(-1, 2)` skal gi False. Her er ett krav brutt hver gang: champagneglass (17 < 20), ølglass (24 < 25) og en negativ plasspris."
assert all((lambda r: (isinstance(r, bool) or (getattr(r, "ndim", None) == 0 and getattr(r.dtype, "kind", None) == "b" and not hasattr(r, "__len__"))) and bool(r) is False)(priser(a, b)) for a, b in [(0, 1.5), (20, 0), (50, -1)]), "`priser(0, 1.5)`, `priser(20, 0)` og `priser(50, -1)` skal gi False. Her er også ett krav brutt hver gang: champagneglass (18 < 20), ølglass (20 < 25) og en negativ kilopris. For (0, 1.5) er hele tilbudet 2700 kr, mer enn 2625, men det dekker ikke champagneglassene."
assert all((lambda r: (isinstance(r, bool) or (getattr(r, "ndim", None) == 0 and getattr(r.dtype, "kind", None) == "b" and not hasattr(r, "__len__"))) and bool(r) is True)(priser(a, b)) for a, b in [(15, 0.5), (0, 2), (25, 0)]), "`priser(15, 0.5)`, `priser(0, 2)` og `priser(25, 0)` skal gi True. En pris kan være null, og ressursene kan være verdt mer enn inntekten."

## RIGHT ##
def priser(u, v):
    return u >= 0 and v >= 0 and u + 20*v >= 25 and u + 12*v >= 20

## WRONG ##
def priser(u, v):
    return u >= 0 and v >= 0 and u + 20*v >= 25
```
#### 3. Flest hele partier av type 2

I fane 7.3 velger vi først antall partier $x$ av type 1. Så fyller vi opp med så mange hele partier $y$ av type 2 som alle tre maskinene rekker. Fullfør `storste_y(x, tid)` så den returnerer denne største $y$ som et helt tall. Argumentet `tid` er en NumPy-array med ledige minutter på maskinene A, B og C, for eksempel `np.array([30, 60, 150])`. Et parti av type 1 bruker 10, 30 og 50 minutter på A, B og C, og et parti av type 2 bruker 10, 10 og 30 minutter. Lag disse to arrayene med `np.array`. Trekk $x$ ganger minuttene for type 1 fra `tid`. Da har du tiden som er igjen på hver maskin. Del på minuttene for type 2 og rund ned med `//` (for eksempel gir `100 // 30` tallet 3). Det gir antall hele partier hver maskin rekker. Returner det minste av de tre tallene med `np.min`. Du kan anta at $x$ partier av type 1 får plass. For eksempel skal `storste_y(1, np.array([30, 60, 150]))` gi 2. Det er igjen 20, 30 og 100 minutter, og det rekker til 2, 3 og 3 hele partier.

```{.py-exercise}
#| label: optimisation-dual-max-batches
#| caption: Flest hele partier av type 2
#| task: "I fane 7.3 velger vi først antall partier x av type 1. Så fyller vi opp med så mange hele partier y av type 2 som alle tre maskinene rekker. Fullfør storste_y(x, tid) så den returnerer denne største y som et helt tall. Argumentet tid er en NumPy-array med ledige minutter på maskinene A, B og C, for eksempel np.array([30, 60, 150]). Et parti av type 1 bruker 10, 30 og 50 minutter på A, B og C, og et parti av type 2 bruker 10, 10 og 30 minutter. Lag disse to arrayene med np.array. Trekk x ganger minuttene for type 1 fra tid. Da har du tiden som er igjen på hver maskin. Del på minuttene for type 2 og rund ned med // (for eksempel gir 100 // 30 tallet 3). Det gir antall hele partier hver maskin rekker. Returner det minste av de tre tallene med np.min. Du kan anta at x partier av type 1 får plass. For eksempel skal storste_y(1, np.array([30, 60, 150])) gi 2. Det er igjen 20, 30 og 100 minutter, og det rekker til 2, 3 og 3 hele partier."
import numpy as np

def storste_y(x, tid):
    # Lag arrayene med minutter per parti av type 1 og av type 2.
    # Finn tiden som er igjen på hver maskin og hvor mange hele partier av type 2 den rekker.
    # Returner det minste av disse tallene.
    pass

## TESTS ##
assert (lambda r: isinstance(r, __import__("numbers").Real) and not isinstance(r, bool) and abs(r - (2)) < 1e-8)(storste_y(1, __import__("numpy").array([30, 60, 150]))), "Etter ett parti av type 1 er det igjen 20, 30 og 100 minutter. Det rekker til 2, 3 og 3 hele partier av type 2. Alle maskinene må rekke jobben, så svaret er det minste tallet, 2."
assert all((lambda r: isinstance(r, __import__("numbers").Real) and not isinstance(r, bool) and abs(r - y) < 1e-8)(storste_y(*a)) for a, y in [((0, __import__("numpy").array([30, 60, 150])), 3), ((2, __import__("numpy").array([30, 60, 150])), 0)]), "Som i tabellen i fane 7.3 skal `storste_y(0, np.array([30, 60, 150]))` gi 3 og `storste_y(2, np.array([30, 60, 150]))` gi 0."
assert (lambda r: isinstance(r, __import__("numbers").Real) and not isinstance(r, bool) and abs(r - (1)) < 1e-8)(storste_y(1, __import__("numpy").array([30, 60, 100]))), "`storste_y(1, np.array([30, 60, 100]))` skal gi 1. Maskin C har 50 minutter igjen. Det rekker til 50/30 ≈ 1,67 partier, altså bare ett helt parti."
assert (lambda r: isinstance(r, __import__("numbers").Real) and not isinstance(r, bool) and abs(r - (4)) < 1e-8)(storste_y(0, __import__("numpy").array([50, 90, 140]))), "`storste_y(0, np.array([50, 90, 140]))` skal gi 4. Bruk tidene i `tid`. Maskin C rekker 140/30 ≈ 4,67 partier, og bare hele partier teller."

## RIGHT ##
import numpy as np

def storste_y(x, tid):
    type1 = np.array([10, 30, 50])
    type2 = np.array([10, 10, 30])
    igjen = tid - type1*x
    return np.min(igjen // type2)

## WRONG ##
import numpy as np

def storste_y(x, tid):
    type1 = np.array([10, 30, 50])
    type2 = np.array([10, 10, 30])
    igjen = tid - type1*x
    return np.min(igjen / type2)
```
#### 4. Det billigste tillatte tilbudet

I fane 7.2 er det laveste tillatte tilbudet like stort som den største inntekten, 2625 kr. Startkoden leter etter dette tilbudet på et gitter, som i fane 1.3. Argumentet `plast` er plastlageret i kg. Koden prøver 13 kilopriser $v$ fra 0 til 1,5 kr. For hver $v$ velger den en plasspris $u$ og regner ut tilbudet $120u+\text{plast}\cdot v$. Så returnerer den det laveste tilbudet som et tall. Men startkoden velger $u=25-20v$, som bare dekker ølglassene. Derfor gir `laveste_tilbud(1800)` nå 2100. Det kan ikke stemme. Planen $(45,75)$ gir 2625 kr, og et tillatt tilbud er aldri lavere enn inntekten fra en tillatt plan (svak dualitet). Ved $v=1{,}5$ blir $u=-5$, og ressursene til én kasse champagneglass er bare verdt 13 kr.

Endre linjen som lager `u`. Plassprisen må være minst $25-20v$ for ølglass og minst $20-12v$ for champagneglass. Den laveste plassprisen som dekker begge, er den største av de to tallene. Bruk `np.maximum(a, b)`, som velger det største tallet på hver plass i to arrays. Den virker som `np.minimum` i fane 6.2, bare motsatt. Den vanlige `max` virker ikke på hele arrays. Etterpå skal `laveste_tilbud(1800)` gi 2625. Du kan anta at `plast` er mellom 1500 og 3000 kg.

```{.py-exercise}
#| label: optimisation-dual-lowest-offer
#| caption: Det billigste tillatte tilbudet
#| task: "I fane 7.2 er det laveste tillatte tilbudet like stort som den største inntekten, 2625 kr. Startkoden leter etter dette tilbudet på et gitter, som i fane 1.3. Argumentet plast er plastlageret i kg. Koden prøver 13 kilopriser v fra 0 til 1,5 kr. For hver v velger den en plasspris u og regner ut tilbudet 120*u + plast*v. Så returnerer den det laveste tilbudet som et tall. Men startkoden velger u = 25 - 20*v, som bare dekker ølglassene. Derfor gir laveste_tilbud(1800) nå 2100. Det kan ikke stemme. Planen (45, 75) gir 2625 kr, og et tillatt tilbud er aldri lavere enn inntekten fra en tillatt plan (svak dualitet). Ved v = 1,5 blir u = -5, og ressursene til én kasse champagneglass er bare verdt 13 kr. Endre linjen som lager u. Plassprisen må være minst 25 - 20*v for ølglass og minst 20 - 12*v for champagneglass. Den laveste plassprisen som dekker begge, er den største av de to tallene. Bruk np.maximum(a, b), som velger det største tallet på hver plass i to arrays. Den virker som np.minimum i fane 6.2, bare motsatt. Den vanlige max virker ikke på hele arrays. Etterpå skal laveste_tilbud(1800) gi 2625. Du kan anta at plast er mellom 1500 og 3000 kg."
import numpy as np

def laveste_tilbud(plast):
    # 13 kilopriser fra 0 til 1,5 kr
    v = np.linspace(0, 1.5, 13)
    # Plassprisen for hver kilopris
    u = 25 - 20*v
    samlet = 120*u + plast*v
    return np.min(samlet)

## TESTS ##
assert (lambda r: isinstance(r, __import__("numbers").Real) and not isinstance(r, bool) and abs(r - (2625)) < 1e-6)(laveste_tilbud(1800)), "Det laveste tillatte tilbudet skal være 2625 kr, like mye som den største inntekten. Får du mindre, dekker u ikke begge kassetypene."
assert (lambda r: isinstance(r, __import__("numbers").Real) and not isinstance(r, bool) and abs(r - (2630)) < 1e-6)(laveste_tilbud(1808)), "`laveste_tilbud(1808)` skal gi 2630. Med 8 kg mer plast øker tilbudet med 8 · 0,625 = 5 kr, som i fane 7.2."
assert (lambda r: isinstance(r, __import__("numbers").Real) and not isinstance(r, bool) and abs(r - (2437.5)) < 1e-6)(laveste_tilbud(1500)), "`laveste_tilbud(1500)` skal gi 2437,5. Da er det billigste tilbudet u = 12,5 og v = 0,625."
assert (lambda r: isinstance(r, __import__("numbers").Real) and not isinstance(r, bool) and abs(r - (3000)) < 1e-6)(laveste_tilbud(3000)), "`laveste_tilbud(3000)` skal gi 3000. Med så mye plast er det billigste tilbudet v = 0 og u = 25."

## RIGHT ##
import numpy as np

def laveste_tilbud(plast):
    # 13 kilopriser fra 0 til 1,5 kr
    v = np.linspace(0, 1.5, 13)
    # Plassprisen for hver kilopris
    u = np.maximum(25 - 20*v, 20 - 12*v)
    samlet = 120*u + plast*v
    return np.min(samlet)

## WRONG ##
import numpy as np

def laveste_tilbud(plast):
    # 13 kilopriser fra 0 til 1,5 kr
    v = np.linspace(0, 1.5, 13)
    # Plassprisen for hver kilopris
    u = np.minimum(25 - 20*v, 20 - 12*v)
    samlet = 120*u + plast*v
    return np.min(samlet)
```
#### 5. Alle de beste hele planene

I fane 7.3 prøver vi alle hele planer for skruefabrikken, og to planer er best. Både $(1,2)$ og $(2,0)$ gir 800 kr. Startkoden går gjennom de samme 16 planene. Argumentene `pris1` og `pris2` er inntekten i kroner per parti av type 1 og type 2. For hver tillatt plan sammenligner koden inntekten med `best`, den høyeste inntekten så langt. Når en plan gir mer, lager den en ny liste med bare denne planen. Derfor gir `beste_planer(400, 200)` nå `[(1, 2)]`, men den skal gi `[(1, 2), (2, 0)]`.

Endre koden så den returnerer en liste med alle planene $(x, y)$ som gir den høyeste inntekten. Hver plan skal stå én gang. Legg til en `elif`-gren (ellers hvis) som legger planen bakerst i listen med `append` når inntekten er lik `best`. Rekkefølgen i listen spiller ingen rolle.

```{.py-exercise}
#| label: optimisation-dual-best-plans
#| caption: Alle de beste hele planene
#| task: "I fane 7.3 prøver vi alle hele planer for skruefabrikken, og to planer er best. Både (1, 2) og (2, 0) gir 800 kr. Startkoden går gjennom de samme 16 planene. Argumentene pris1 og pris2 er inntekten i kroner per parti av type 1 og type 2. For hver tillatt plan sammenligner koden inntekten med best, den høyeste inntekten så langt. Når en plan gir mer, lager den en ny liste med bare denne planen. Derfor gir beste_planer(400, 200) nå [(1, 2)], men den skal gi [(1, 2), (2, 0)]. Endre koden så den returnerer en liste med alle planene (x, y) som gir den høyeste inntekten. Hver plan skal stå én gang. Legg til en elif-gren (ellers hvis) som legger planen bakerst i listen med append når inntekten er lik best. Rekkefølgen i listen spiller ingen rolle."
import numpy as np

def beste_planer(pris1, pris2):
    tid = np.array([30, 60, 150])     # minutter på A, B og C
    type1 = np.array([10, 30, 50])    # minutter per parti av type 1
    type2 = np.array([10, 10, 30])    # minutter per parti av type 2
    best = -1                         # lavere enn alle mulige inntekter
    planer = []
    for x in range(4):
        for y in range(4):
            # np.all gir True når alle tre maskinene har nok tid.
            if np.all(type1*x + type2*y <= tid):
                inntekt = pris1*x + pris2*y
                if inntekt > best:
                    best = inntekt
                    planer = [(x, y)]
    return planer

## TESTS ##
assert (lambda r: isinstance(r, (list, tuple)) and sorted(tuple(int(t) for t in p) for p in r) == [(1, 2), (2, 0)])(beste_planer(400, 200)), "Både (1, 2) og (2, 0) gir 800 kr, så `beste_planer(400, 200)` skal gi begge. En plan som gir like mye som `best`, skal legges til i listen."
assert (lambda r: isinstance(r, (list, tuple)) and sorted(tuple(int(t) for t in p) for p in r) == [(0, 3), (1, 2)])(beste_planer(200, 200)), "`beste_planer(200, 200)` skal gi (0, 3) og (1, 2), som begge gir 600 kr. Når en plan gir mer enn `best`, skal listen begynne på nytt."
assert all((lambda r: isinstance(r, (list, tuple)) and sorted(tuple(int(t) for t in p) for p in r) == e)(beste_planer(*a)) for a, e in [((500, 200), [(2, 0)]), ((100, 300), [(0, 3)]), ((300, 200), [(1, 2)])]), "Når én plan er best, skal listen bare ha den: `beste_planer(500, 200)` skal gi [(2, 0)], `beste_planer(100, 300)` [(0, 3)] og `beste_planer(300, 200)` [(1, 2)]."
assert (lambda r: isinstance(r, (list, tuple)) and sorted(tuple(int(t) for t in p) for p in r) == [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (2, 0)])(beste_planer(0, 0)), "`beste_planer(0, 0)` skal gi alle de 8 tillatte planene, fordi alle gir 0 kr. Hver plan skal stå én gang."

## RIGHT ##
import numpy as np

def beste_planer(pris1, pris2):
    tid = np.array([30, 60, 150])     # minutter på A, B og C
    type1 = np.array([10, 30, 50])    # minutter per parti av type 1
    type2 = np.array([10, 10, 30])    # minutter per parti av type 2
    best = -1                         # lavere enn alle mulige inntekter
    planer = []
    for x in range(4):
        for y in range(4):
            # np.all gir True når alle tre maskinene har nok tid.
            if np.all(type1*x + type2*y <= tid):
                inntekt = pris1*x + pris2*y
                if inntekt > best:
                    best = inntekt
                    planer = [(x, y)]
                elif inntekt == best:
                    planer.append((x, y))
    return planer

## WRONG ##
import numpy as np

def beste_planer(pris1, pris2):
    tid = np.array([30, 60, 150])     # minutter på A, B og C
    type1 = np.array([10, 30, 50])    # minutter per parti av type 1
    type2 = np.array([10, 10, 30])    # minutter per parti av type 2
    best = -1                         # lavere enn alle mulige inntekter
    planer = []
    for x in range(4):
        for y in range(4):
            # np.all gir True når alle tre maskinene har nok tid.
            if np.all(type1*x + type2*y <= tid):
                inntekt = pris1*x + pris2*y
                if inntekt >= best:
                    best = inntekt
                    planer.append((x, y))
    return planer
```
### 6. Feilsøking – Negativ pris per plass {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet skal finne prisene $u$ og $v$ fra fane 7.2. Begge kassetypene lages, så begge priskravene skal gjelde med likhet: $u+20v=25$ og $u+12v=20$. Ligningene løses med `lstsq` som i kapittel 3. Tilbudet for alle ressursene skal da bli 2625 kr, like mye som den største inntekten. I stedet blir prisen per plass negativ. Sett prisene fra utskriften inn i de to ligningene. Hvilke ligninger har programmet egentlig løst? Kjør også med 1808 kg plast. Da skal tilbudet øke med 5 kr, som inntekten i kapittel 6.

```{.pyodide-python}
#| label: optimisation-dual-debug
#| task: "Programmet skal finne prisene $u$ og $v$ fra fane 7.2. Begge kassetypene lages, så begge priskravene skal gjelde med likhet: $u+20v=25$ og $u+12v=20$. Ligningene løses med `lstsq` som i kapittel 3. Tilbudet for alle ressursene skal da bli 2625 kr, like mye som den største inntekten. I stedet blir prisen per plass negativ. Sett prisene fra utskriften inn i de to ligningene. Hvilke ligninger har programmet egentlig løst? Kjør også med 1808 kg plast. Da skal tilbudet øke med 5 kr, som inntekten i kapittel 6. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

# Rader: plass og plast. Kolonner: ølglass og champagneglass.
bruk = np.array([[1, 1], [20, 12]])
inntekt_kasse = [25, 20]
plast = 1800

# Begge kassetypene lages, så begge priskravene gjelder med likhet.
u, v = np.linalg.lstsq(bruk, inntekt_kasse, rcond=None)[0]
print("Pris per plass i kr", round(u, 3))
print("Pris per kg plast i kr", round(v, 3))
print("Tilbud for alle ressursene i kr", round(120*u + plast*v, 2))
```
