I oppgave 1–3 erstatter du `pass` med egen kode. Bruk `return` for å gi tilbake svaret. I oppgave 4 og 5 endrer du startkoden. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Tilbud på alle ressursene

Fullfør `tilbud(u, v)`. Returner samlet pris i kroner for 120 kasseplasser til $u$ kr per plass og 1800 kg plast til $v$ kr per kg.

```{py-exercise}
#| label: opti-g-dual-sum
#| caption: Tilbud på alle ressursene
#| task: "Fullfør tilbud(u, v). Returner samlet pris i kroner for 120 kasseplasser til u kr per plass og 1800 kg plast til v kr per kg."
#| show-test-hints: true
def tilbud(u, v):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (120)) < 1e-8)(tilbud(1, 0)), "Når plasten er gratis, betaler du bare for plassene."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1800)) < 1e-8)(tilbud(0, 1)), "Gang kiloprisen med hele plastmengden."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2700)) < 1e-8)(tilbud(15, 0.5)), "Legg sammen verdien av plass og plast."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2625)) < 1e-8)(tilbud(12.5, 0.625)), "Behold alle desimalene i prisene."

## RIGHT ##
def tilbud(u, v):
    return 120*u + 1800*v

## WRONG ##
def tilbud(u, v):
    return 1800*u + 120*v
```

#### 2. Ressursverdien for én kasse

Fullfør `kasse(u, v, kg)`. Returner verdien av ressursene til én kasse som bruker én plass. Argumentet `kg` er plastmengden i kilogram. Prisen per plass er $u$ og prisen per kg er $v$.

```{py-exercise}
#| label: opti-g-dual-kasse
#| caption: Ressursverdien for én kasse
#| task: "Fullfør kasse(u, v, kg). Returner verdien av ressursene til én kasse som bruker én plass. Argumentet kg er plastmengden i kilogram. Prisen per plass er u og prisen per kg er v."
#| show-test-hints: true
def kasse(u, v, kg):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (25)) < 1e-8)(kasse(12.5, 0.625, 20)), "Ta med prisen på én plass og 20 kg plast."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (20)) < 1e-8)(kasse(12.5, 0.625, 12)), "Plastmengden endrer seg fra én kassetype til en annen."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (11)) < 1e-8)(kasse(3, 2, 4)), "Gang kiloprisen med antall kg."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5)) < 1e-8)(kasse(5, 0, 15)), "Selv om plasten er gratis, koster plassen penger."

## RIGHT ##
def kasse(u, v, kg):
    return u + kg*v

## WRONG ##
def kasse(u, v, kg):
    return kg*(u + v)
```

#### 3. Er prisene tillatt?

Fullfør `priser(u, v)`. Returner `True` hvis $u,v\ge0$, $u+20v\ge25$ og $u+12v\ge20$. Returner ellers `False`. Bruk gjerne `and`.

```{py-exercise}
#| label: opti-g-dual-priser
#| caption: Er prisene tillatt?
#| task: "Fullfør priser(u, v). Returner True hvis u og v er minst null, u + 20*v er minst 25 og u + 12*v er minst 20. Returner ellers False. Bruk gjerne and."
#| show-test-hints: true
def priser(u, v):
    pass

## TESTS ##
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is True)(priser(12.5, 0.625)), "Likhet er tillatt i begge priskravene."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is True)(priser(15, 0.5)), "Ressursene kan være verdt mer enn glassene."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(priser(20, 0)), "Sjekk om tilbudet dekker ølglassene."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(priser(5, 1)), "Sjekk også kravet for champagneglassene."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(priser(-1, 2)), "Prisen per plass må være minst null."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(priser(50, -1)), "Kiloprisen må være minst null."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is True)(priser(0, 2)), "Plassene kan være gratis når plastprisen er høy nok."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is True)(priser(25, 0)), "En kilopris på null er tillatt når plassene dekker begge kravene."

## RIGHT ##
def priser(u, v):
    return u >= 0 and v >= 0 and u + 20*v >= 25 and u + 12*v >= 20

## WRONG ##
def priser(u, v):
    return u >= 0 and v >= 0 and u + 20*v >= 25
```

#### 4. Tid igjen på maskin B

Startkoden returnerer ledig tid på maskin A. Endre `ledig(x, y)` så den gir ledig tid på B i minutter. B har 60 minutter og bruker 30 per parti av type 1 og 10 per parti av type 2. Et negativt svar viser hvor mange minutter som mangler.

```{py-exercise}
#| label: opti-g-dual-maskin
#| caption: Tid igjen på maskin B
#| task: "Startkoden returnerer ledig tid på maskin A. Endre ledig(x, y) så den gir ledig tid på B i minutter. B har 60 minutter og bruker 30 per parti av type 1 og 10 per parti av type 2. Et negativt svar viser hvor mange minutter som mangler."
#| show-test-hints: true
def ledig(x, y):
    return 30 - 10*x - 10*y

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (60)) < 1e-8)(ledig(0, 0)), "Bytt til kapasiteten på B."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(ledig(2, 0)), "To partier av type 1 bruker hele tiden på B."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (10)) < 1e-8)(ledig(1, 2)), "Ett parti av type 1 og to av type 2 tar 50 minutter."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-20)) < 1e-8)(ledig(2, 2)), "Trekk forbruket fra kapasiteten selv ved overforbruk."

## RIGHT ##
def ledig(x, y):
    return 60 - 30*x - 10*y

## WRONG ##
def ledig(x, y):
    return 30 - 10*x - 10*y
```

#### 5. En grense for hele partier

Inntekten for hele partier er alltid et multiplum av 200 kr. Startkoden gir antall hele 200-kronersbeløp i en øvre grense `tak`. I Python gir `//` heltallsdivisjon. Endre `grense(tak)` så den returnerer det største multiplumet av 200 som er høyst `tak`. For eksempel skal `grense(900)` gi 800 kr.

```{py-exercise}
#| label: opti-g-dual-grense
#| caption: En grense for hele partier
#| task: "Startkoden gir antall hele 200-kronersbeløp i en øvre grense tak. I Python gir // heltallsdivisjon. Endre grense(tak) så den returnerer det største multiplumet av 200 som er høyst tak. For eksempel skal grense(900) gi 800 kr."
#| show-test-hints: true
def grense(tak):
    antall = tak // 200
    return antall

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (800)) < 1e-8)(grense(900)), "Du har fire hele beløp. Hvor mange kroner er det?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (800)) < 1e-8)(grense(800)), "En grense som allerede er et multiplum av 200, kan stå."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(grense(199)), "Her er det ikke plass til ett helt beløp."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1000)) < 1e-8)(grense(1199)), "Pass på at grensen ikke blir høyere enn taket."

## RIGHT ##
def grense(tak):
    antall = tak // 200
    return 200*antall

## WRONG ##
def grense(tak):
    antall = tak // 200
    return antall
```

### 6. Feilsøking – Negativ pris per plass {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet skal finne prisene $u$ og $v$ fra fane 7.2. Begge kassetypene lages, så begge priskravene skal gjelde med likhet: $u+20v=25$ og $u+12v=20$. Ligningene løses med `lstsq` som i kapittel 3. Tilbudet for alle ressursene skal da bli 2625 kr, like mye som den største inntekten. I stedet blir prisen per plass negativ. Sett prisene fra utskriften inn i de to ligningene. Hvilke ligninger har programmet egentlig løst? Kjør også med 1808 kg plast. Da skal tilbudet øke med 5 kr, som inntekten i kapittel 6.

```{pyodide-python}
#| label: debug-opti-g-dual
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
