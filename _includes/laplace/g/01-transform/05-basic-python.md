I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. En avtakende spenning

Funksjonen `dempet(a, s)` skal gi laplacetransformen av en spenning som avtar, $f(t)=e^{-at}$, som i fane 1.1. Der fant vi $F(s)=\frac{1}{s+a}$. Fullfør `dempet(a, s)` slik at den returnerer denne verdien som et tall. Anta at $s>0$ og $a\geq 0$. Med $a=0$ er signalet konstant lik 1, og da blir svaret $1/s$. For eksempel skal `dempet(1, 2)` gi $1/(2+1)=1/3\approx 0{,}3333$.

```{.py-exercise}
#| label: laplace-transform-decaying-voltage
#| caption: En avtakende spenning
#| task: "Funksjonen dempet(a, s) skal gi laplacetransformen av en spenning som avtar, f(t) = e^(-at), som i fane 1.1. Der fant vi F(s) = 1/(s+a). Fullfør dempet(a, s) slik at den returnerer denne verdien som et tall. Anta at s > 0 og a ≥ 0. Med a = 0 er signalet konstant lik 1, og da blir svaret 1/s. For eksempel skal dempet(1, 2) gi 1/(2+1) = 1/3 ≈ 0,3333."
def dempet(a, s):
    # Regn ut brøken fra fane 1.1 og returner den.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1/3)) < 1e-8)(dempet(1, 2)), "Transformen er 1 delt på summen s + a. Sett parentes rundt summen. `dempet(1, 2)` skal gi 1/3 ≈ 0.3333."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.2)) < 1e-8)(dempet(3, 2)), "`dempet(3, 2)` skal gi 1/(2 + 3) = 0.2."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(dempet(0.5, 1.5)), "`dempet(0.5, 1.5)` skal gi 1/(1.5 + 0.5) = 0.5."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(dempet(0, 4)), "Med a = 0 er signalet konstant lik 1. `dempet(0, 4)` skal gi 1/4 = 0.25."

## RIGHT ##
def dempet(a, s):
    return 1 / (s + a)

## WRONG ##
def dempet(a, s):
    return 1 / s + a
```
#### 2. Cosinus og sinus fra én brøk

Funksjonen `cos_sin_par(b, s)` skal gi transformene av $\cos(bt)$ og $\sin(bt)$ på én gang, slik vi fant dem i fane 1.2. For reell $s>0$ er $\frac{1}{s-jb}=\frac{s}{s^2+b^2}+j\,\frac{b}{s^2+b^2}$. Realdelen er transformen av $\cos(bt)$, og imaginærdelen er transformen av $\sin(bt)$. Fullfør `cos_sin_par(b, s)`. Regn først ut det komplekse tallet $z=1/(s-jb)$. I Python skriver vi $j$ som `1j`, så $jb$ blir `1j*b`. Returner så et par med realdelen først og imaginærdelen etterpå. `z.real` gir realdelen og `z.imag` gir imaginærdelen. Anta at $s>0$ og at $b$ er et reelt tall. For eksempel er $1/(1-2j)=(1+2j)/5$, så `cos_sin_par(2, 1)` skal gi paret `(0.2, 0.4)`.

```{.py-exercise}
#| label: laplace-transform-cos-sin-pair
#| caption: Cosinus og sinus fra én brøk
#| task: "Funksjonen cos_sin_par(b, s) skal gi transformene av cos(bt) og sin(bt) på én gang, slik vi fant dem i fane 1.2. For reell s > 0 er 1/(s - jb) = s/(s^2 + b^2) + j·b/(s^2 + b^2). Realdelen er transformen av cos(bt), og imaginærdelen er transformen av sin(bt). Fullfør cos_sin_par(b, s). Regn først ut det komplekse tallet z = 1/(s - jb). I Python skriver vi j som 1j, så jb blir 1j*b. Returner så et par med realdelen først og imaginærdelen etterpå. z.real gir realdelen og z.imag gir imaginærdelen. Anta at s > 0 og at b er et reelt tall. For eksempel er 1/(1 - 2j) = (1 + 2j)/5, så cos_sin_par(2, 1) skal gi paret (0.2, 0.4)."
def cos_sin_par(b, s):
    # Regn ut det komplekse tallet z (j skrives 1j i Python).
    # Returner realdelen og imaginærdelen av z som et par.
    pass

## TESTS ##
assert (lambda v: (isinstance(v, (tuple, list)) or getattr(v, 'ndim', None) == 1) and len(v) == 2 and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, (0.2, 0.4))))(cos_sin_par(2, 1)), "Realdelen av z = 1/(s - jb) er transformen av cos(bt), og imaginærdelen er transformen av sin(bt). `cos_sin_par(2, 1)` skal gi (0.2, 0.4), fordi 1/(1 - 2j) = (1 + 2j)/5."
assert (lambda v: (isinstance(v, (tuple, list)) or getattr(v, 'ndim', None) == 1) and len(v) == 2 and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) for x in v))(cos_sin_par(3, 4)), "Returner et par med to reelle tall, ikke det komplekse tallet z selv. `z.real` og `z.imag` gir de to delene."
assert (lambda v: (isinstance(v, (tuple, list)) or getattr(v, 'ndim', None) == 1) and len(v) == 2 and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, (0.16, 0.12))))(cos_sin_par(3, 4)), "`cos_sin_par(3, 4)` skal gi (0.16, 0.12). Realdelen (cosinus) kommer først, og begge tallene er positive her."
assert (lambda v: (isinstance(v, (tuple, list)) or getattr(v, 'ndim', None) == 1) and len(v) == 2 and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, (0.47058823529411764, 0.11764705882352941))))(cos_sin_par(0.5, 2)), "`cos_sin_par(0.5, 2)` skal gi omtrent (0.4706, 0.1176). Nevneren er s - jb, med minus."
assert (lambda v: (isinstance(v, (tuple, list)) or getattr(v, 'ndim', None) == 1) and len(v) == 2 and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, (0.16, -0.12))))(cos_sin_par(-3, 4)), "`cos_sin_par(-3, 4)` skal gi (0.16, -0.12). Med negativ b blir imaginærdelen negativ, fordi sin(-3t) = -sin(3t)."
assert (lambda v: (isinstance(v, (tuple, list)) or getattr(v, 'ndim', None) == 1) and len(v) == 2 and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, (0.5, 0))))(cos_sin_par(0, 2)), "Med b = 0 er cos(0t) = 1 og sin(0t) = 0. `cos_sin_par(0, 2)` skal gi (0.5, 0)."

## RIGHT ##
def cos_sin_par(b, s):
    z = 1 / (s - 1j*b)
    return (z.real, z.imag)

## WRONG ##
def cos_sin_par(b, s):
    z = 1 / (s + 1j*b)
    return (z.real, z.imag)
```
#### 3. Ledd for ledd

Funksjonen `ledd_for_ledd(c, a, s)` skal gi laplacetransformen av et signal med flere ledd, $f(t)=c_0e^{-a_0t}+c_1e^{-a_1t}+\dots$. Transformen er lineær, så vi kan regne ledd for ledd, som i fane 1.2. Da blir $F(s)=\frac{c_0}{s+a_0}+\frac{c_1}{s+a_1}+\dots$, altså brøken fra oppgave 1 for hvert ledd, ganget med tallet foran. Tallet $c_k$ står i `c[k]`, og $a_k$ står i `a[k]`. Listene `c` og `a` er like lange og har minst ett tall. Med $a_k=0$ er leddet konstanten $c_k$, og brøken blir $c_k/s$. Anta at $s>0$ og at alle $a_k\geq 0$. Returner $F(s)$ som et tall. Start med summen 0, og bruk `for k in range(len(c)):` til å legge til ett ledd om gangen. For eksempel er $f(t)=2+3e^{-t}$ gitt ved `c = [2, 3]` og `a = [0, 1]`. Da skal `ledd_for_ledd([2, 3], [0, 1], 1)` gi $2/1+3/2=3{,}5$.

```{.py-exercise}
#| label: laplace-transform-term-by-term
#| caption: Ledd for ledd
#| task: "Funksjonen ledd_for_ledd(c, a, s) skal gi laplacetransformen av et signal med flere ledd, f(t) = c_0·e^(-a_0·t) + c_1·e^(-a_1·t) + ... . Transformen er lineær, så vi kan regne ledd for ledd, som i fane 1.2. Da blir F(s) = c_0/(s + a_0) + c_1/(s + a_1) + ..., altså brøken fra oppgave 1 for hvert ledd, ganget med tallet foran. Tallet c_k står i c[k], og a_k står i a[k]. Listene c og a er like lange og har minst ett tall. Med a_k = 0 er leddet konstanten c_k, og brøken blir c_k/s. Anta at s > 0 og at alle a_k ≥ 0. Returner F(s) som et tall. Start med summen 0, og bruk for k in range(len(c)): til å legge til ett ledd om gangen. For eksempel er f(t) = 2 + 3e^(-t) gitt ved c = [2, 3] og a = [0, 1]. Da skal ledd_for_ledd([2, 3], [0, 1], 1) gi 2/1 + 3/2 = 3,5."
def ledd_for_ledd(c, a, s):
    # Start med summen 0.
    # Gå gjennom k = 0, 1, ..., len(c) - 1 og legg til ledd nummer k.
    # Returner summen.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.5)) < 1e-8)(ledd_for_ledd([2, 3], [0, 1], 1)), "Legg sammen brøken c[k]/(s + a[k]) for alle k. `ledd_for_ledd([2, 3], [0, 1], 1)` skal gi 2/1 + 3/2 = 3.5."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.05)) < 1e-8)(ledd_for_ledd([1, -1, 2], [0, 2, 0.5], 2)), "`ledd_for_ledd([1, -1, 2], [0, 2, 0.5], 2)` skal gi 1/2 - 1/4 + 2/2.5 = 1.05. Ta med alle leddene, også det første og det siste."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(ledd_for_ledd([4], [1], 3)), "Med bare ett ledd skal `ledd_for_ledd([4], [1], 3)` gi 4/(3 + 1) = 1."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.6063492063492064)) < 1e-8)(ledd_for_ledd([0.5, 1, 1.5, 2], [1, 2, 3, 4], 0.5)), "`ledd_for_ledd([0.5, 1, 1.5, 2], [1, 2, 3, 4], 0.5)` skal gi omtrent 1.6063. Summen skal vokse med ett ledd for hver k, ikke begynne på nytt."

## RIGHT ##
def ledd_for_ledd(c, a, s):
    F = 0
    for k in range(len(c)):
        F = F + c[k] / (s + a[k])
    return F

## WRONG ##
def ledd_for_ledd(c, a, s):
    F = 0
    for k in range(len(c)):
        F = c[k] / (s + a[k])
    return F
```
#### 4. Transformen som et areal

Funksjonen `numerisk_transform(a, s)` skal finne laplacetransformen av $f(t)=e^{-at}$ som et areal, slik figuren i fane 1.1 viser, og returnere et tall nær den eksakte verdien $1/(s+a)$. Definisjonen er $F(s)=\int_0^\infty e^{-st}f(t)\,dt$. Programmet lager tidspunkter `t` fra 0 til 40 sekunder med `np.linspace`. Avstanden mellom to tidspunkter er `dt`, altså 0,001 s. Programmet ganger signalet med vekten i hvert tidspunkt og legger sammen høyde ganger bredde med `np.sum(...) * dt`. Etter 40 sekunder er resten av arealet så lite at vi kan se bort fra det. Anta at $a\geq 0$ og $s\geq 0{,}5$. Nå gir `numerisk_transform(1, 1)` omtrent 40, men svaret skal være omtrent $1/(1+1)=0{,}5$. Vekten skal gjøre at sene tidspunkter teller mindre jo større $s$ er. Rett programmet slik at det følger definisjonen. Programmet skal fortsatt regne ut arealet, så ikke returner $1/(s+a)$ direkte.

```{.py-exercise}
#| label: laplace-transform-area-estimate
#| caption: Transformen som et areal
#| task: "Funksjonen numerisk_transform(a, s) skal finne laplacetransformen av f(t) = e^(-at) som et areal, slik figuren i fane 1.1 viser, og returnere et tall nær den eksakte verdien 1/(s+a). Definisjonen er F(s) = integralet fra 0 til uendelig av e^(-st)·f(t) dt. Programmet lager tidspunkter t fra 0 til 40 sekunder med np.linspace. Avstanden mellom to tidspunkter er dt, altså 0,001 s. Programmet ganger signalet med vekten i hvert tidspunkt og legger sammen høyde ganger bredde med np.sum(...) * dt. Etter 40 sekunder er resten av arealet så lite at vi kan se bort fra det. Anta at a ≥ 0 og s ≥ 0,5. Nå gir numerisk_transform(1, 1) omtrent 40, men svaret skal være omtrent 1/(1+1) = 0,5. Vekten skal gjøre at sene tidspunkter teller mindre jo større s er. Rett programmet slik at det følger definisjonen. Programmet skal fortsatt regne ut arealet, så ikke returner 1/(s+a) direkte."
import numpy as np

def numerisk_transform(a, s):
    t = np.linspace(0, 40, 40001)   # tidspunkter fra 0 til 40 s
    dt = t[1] - t[0]                # bredden av hvert steg
    f = np.exp(-a*t)                # signalet i hvert tidspunkt
    vekt = np.exp(s*t)              # vekten i hvert tidspunkt
    return np.sum(vekt * f) * dt    # høyde ganger bredde, summert

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 2e-3)(numerisk_transform(1, 1)), "Vekten e^(-st) skal bli mindre jo senere tidspunktet er. `numerisk_transform(1, 1)` skal gi omtrent 0.5 = 1/(1 + 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1/3)) < 2e-3)(numerisk_transform(1, 2)), "`numerisk_transform(1, 2)` skal gi omtrent 0.3333 = 1/(2 + 1). Et enormt svar betyr at det vektede signalet vokser med tiden."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1/3.5)) < 2e-3)(numerisk_transform(3, 0.5)), "`numerisk_transform(3, 0.5)` skal gi omtrent 0.2857 = 1/(0.5 + 3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 2e-3)(numerisk_transform(0, 2)), "Med a = 0 er signalet konstant lik 1. `numerisk_transform(0, 2)` skal gi omtrent 1/s = 0.5."

## RIGHT ##
import numpy as np

def numerisk_transform(a, s):
    t = np.linspace(0, 40, 40001)
    dt = t[1] - t[0]
    f = np.exp(-a*t)
    vekt = np.exp(-s*t)
    return np.sum(vekt * f) * dt

## WRONG ##
import numpy as np

def numerisk_transform(a, s):
    t = np.linspace(0, 40, 40001)
    dt = t[1] - t[0]
    f = np.exp(-a*t)
    vekt = -np.exp(s*t)
    return np.sum(vekt * f) * dt
```
#### 5. Ramper fra stigningstall

Funksjonen `stykkevis(t, stigning, start)` skal gi verdien ved tiden $t$ av et signal som består av rette linjestykker, som trekantpulsen i fane 1.4. Signalet er 0 før tiden `start[0]`. Fra tiden `start[k]` og fram til neste starttid har det stigningstallet `stigning[k]`. Det siste stigningstallet gjelder resten av tiden. Listene er like lange, og starttidene øker. I fane 1.4 skrev vi et slikt signal som en sum av ramper $r(t-d)=\max(t-d,\,0)$, én rampe for hver starttid $d$. Tallet foran rampen er **endringen** i stigningstall ved $d$, altså det nye stigningstallet minus det forrige. Før `start[0]` er stigningstallet 0. Trekantpulsen har `stigning = [3, -1, 0]` og `start = [0, 1, 4]`. Endringene $3$, $-4$ og $1$ gir $f(t)=3r(t)-4r(t-1)+r(t-4)$. Nå ganger programmet hver rampe med selve stigningstallet `stigning[k]`. Derfor gir `stykkevis(2, [3, -1, 0], [0, 1, 4])` tallet 5, men svaret skal være 2, fordi pulsen er $4-t$ mellom $t=1$ og $t=4$. Endre programmet slik at hver rampe ganges med endringen i stigningstall. Tips: Lag en variabel som husker det forrige stigningstallet.

```{.py-exercise}
#| label: laplace-transform-piecewise-ramps
#| caption: Ramper fra stigningstall
#| task: "Funksjonen stykkevis(t, stigning, start) skal gi verdien ved tiden t av et signal som består av rette linjestykker, som trekantpulsen i fane 1.4. Signalet er 0 før tiden start[0]. Fra tiden start[k] og fram til neste starttid har det stigningstallet stigning[k]. Det siste stigningstallet gjelder resten av tiden. Listene er like lange, og starttidene øker. I fane 1.4 skrev vi et slikt signal som en sum av ramper r(t-d) = max(t-d, 0), én rampe for hver starttid d. Tallet foran rampen er endringen i stigningstall ved d, altså det nye stigningstallet minus det forrige. Før start[0] er stigningstallet 0. Trekantpulsen har stigning = [3, -1, 0] og start = [0, 1, 4]. Endringene 3, -4 og 1 gir f(t) = 3r(t) - 4r(t-1) + r(t-4). Nå ganger programmet hver rampe med selve stigningstallet stigning[k]. Derfor gir stykkevis(2, [3, -1, 0], [0, 1, 4]) tallet 5, men svaret skal være 2, fordi pulsen er 4-t mellom t = 1 og t = 4. Endre programmet slik at hver rampe ganges med endringen i stigningstall. Tips: Lag en variabel som husker det forrige stigningstallet."
def stykkevis(t, stigning, start):
    verdi = 0
    for k in range(len(stigning)):
        rampe = max(t - start[k], 0)    # rampen som starter ved start[k]
        verdi = verdi + stigning[k] * rampe
    return verdi

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(stykkevis(2, [3, -1, 0], [0, 1, 4])), "Tallet foran rampen ved start[k] skal være endringen i stigningstall: stigning[k] minus det forrige stigningstallet. `stykkevis(2, [3, -1, 0], [0, 1, 4])` skal gi 2."
assert all((lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8)(stykkevis(t, [3, -1, 0], [0, 1, 4])) for t, w in ((-1, 0), (0, 0), (0.5, 1.5), (1, 3))), "Før t = 1 er bare den første rampen i gang, og der er endringen 3 - 0 = 3. `stykkevis(0.5, [3, -1, 0], [0, 1, 4])` skal gi 1.5, og verdien før start skal være 0."
assert all((lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v) < 1e-8)(stykkevis(t, [3, -1, 0], [0, 1, 4])) for t in (4, 5, 7)), "Trekantpulsen er 0 fra t = 4. `stykkevis(5, [3, -1, 0], [0, 1, 4])` skal gi 0."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (4)) < 1e-8)(stykkevis(3, [1, 2], [0, 2])), "`stykkevis(3, [1, 2], [0, 2])` skal gi 4: signalet når 2 ved t = 2 og stiger så med 2 per sekund. Den første endringen er stigning[0] - 0."
assert all((lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8)(stykkevis(t, [2, 0, 1], [1, 2, 4])) for t, w in ((0.5, 0), (1.5, 1), (3, 2), (5, 3))), "Dette signalet starter ved t = 1, er flatt fra t = 2 og stiger igjen fra t = 4. `stykkevis(5, [2, 0, 1], [1, 2, 4])` skal gi 3."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(stykkevis(6, [-1, 1, 2], [0, 3, 5])), "Stigningstallene kan være negative. Dette signalet synker til -3 ved t = 3, stiger til -1 ved t = 5 og så med 2 per sekund. `stykkevis(6, [-1, 1, 2], [0, 3, 5])` skal gi 1."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(stykkevis(3, [1, 3, -1], [0, 1, 2])), "Dette signalet stiger med 1 per sekund til t = 1, med 3 per sekund til t = 2 og synker så med 1 per sekund. `stykkevis(3, [1, 3, -1], [0, 1, 2])` skal gi 3."

## RIGHT ##
def stykkevis(t, stigning, start):
    verdi = 0
    forrige = 0
    for k in range(len(stigning)):
        rampe = max(t - start[k], 0)
        endring = stigning[k] - forrige
        verdi = verdi + endring * rampe
        forrige = stigning[k]
    return verdi

## WRONG ##
def stykkevis(t, stigning, start):
    verdi = 0
    for k in range(1, len(stigning)):
        rampe = max(t - start[k], 0)
        endring = stigning[k] - stigning[k-1]
        verdi = verdi + endring * rampe
    return verdi
```
### 6. Feilsøking – En transform som blir for stor {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet skal regne ut laplacetransformen $F(s)$ av trekantpulsen fra fane 1.4. Pulsen er satt sammen av tre ramper som slås på ved 0, 1 og 4 sekunder. Den er aldri negativ, og vekten $e^{-st}$ er høyst 1 når $s>0$. Derfor må $F(s)$ være mindre enn arealet 6. Utskriften gir et større tall ved $s=0{,}5$. Finn feilen. Kjør også med $s=0{,}01$. Da skal $F(s)$ ligge like under 6.

```{.pyodide-python}
#| label: laplace-transform-debug
#| task: "Programmet skal regne ut laplacetransformen F(s) av trekantpulsen fra fane 1.4. Pulsen er satt sammen av tre ramper som slås på ved 0, 1 og 4 sekunder. Den er aldri negativ, og vekten e^(-st) er høyst 1 når s>0. Derfor må F(s) være mindre enn arealet 6. Utskriften gir et større tall ved s=0,5. Finn feilen. Kjør også med s=0,01. Da skal F(s) ligge like under 6. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

def rampe_transform(s):
    # Transformen av rampen r(t) fra tabellen.
    return 1 / s**2

def forsinket_rampe(s, d):
    # Transformen av rampen r(t-d), som slås på ved tiden d.
    return rampe_transform(s + d)

def trekant_transform(s):
    # Trekantpulsen er 3r(t) - 4r(t-1) + r(t-4).
    return 3*forsinket_rampe(s, 0) - 4*forsinket_rampe(s, 1) + forsinket_rampe(s, 4)

for s in (0.5, 1, 2):
    print(f"s = {s}: F(s) = {trekant_transform(s):.3f}")
```
