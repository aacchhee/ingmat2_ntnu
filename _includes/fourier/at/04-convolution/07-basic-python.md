I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake resultatet. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Fasen ved en forsinkelse

Fullfør `fase(w, d)`, som gir faseendringen når et signal kommer `d` sekunder senere. Ifølge andre skiftteorem i fane 4.2 ganges transformen da med $e^{-j\omega d}$. Denne faktoren har lengde 1, så den endrer bare fasen, og endringen er $-\omega d$ radianer. Her er `w` vinkelfrekvensen i radianer per sekund, og `d` er forsinkelsen i sekunder. Returner faseendringen $-w\cdot d$ som et tall. Ikke trekk fra hele omdreininger på $2\pi$, selv om tallet blir stort. For eksempel skal `fase(3, 2)` gi $-6$.

```{.py-exercise}
#| label: fourier-convolution-delay-phase
#| caption: Fasen ved en forsinkelse
#| task: "Fullfør fase(w, d), som gir faseendringen når et signal kommer d sekunder senere. Ifølge andre skiftteorem i fane 4.2 ganges transformen da med e^(-jωd). Denne faktoren har lengde 1, så den endrer bare fasen, og endringen er -ωd radianer. Her er w vinkelfrekvensen i radianer per sekund, og d er forsinkelsen i sekunder. Returner faseendringen -w·d som et tall. Ikke trekk fra hele omdreininger på 2π, selv om tallet blir stort. For eksempel skal fase(3, 2) gi -6."
def fase(w, d):
    # Regn ut faseendringen i radianer og returner den.
    pass

## TESTS ##
check(fase(3, 2), -6, 'Her er både ω og d positive, så faseendringen −ω·d er negativ.')
check(fase(4.5, 1.75), -7.875, 'Behold hele faseendringen, også når den er større enn 2π i absoluttverdi.')
all((check(fase(w, d), r) for w, d, r in ((0.35, 1.5, -0.525), (-2, 2, 4))))
all((check(fase(w, d), 0, 'Uten frekvens eller uten forsinkelse endres ikke fasen.') for w, d in ((0, 1), (1, 0))))
check(fase(1.2345, 3), -3.7035, 'Ikke rund av svaret inne i funksjonen.')

## RIGHT ##
def fase(w, d):
    return -w*d

## WRONG ##
def fase(w, d):
    return w*d
```
#### 2. To kopier av spekteret

Fullfør `modulert(w, a)`, som regner ut spekteret etter modulasjon for mange vinkelfrekvenser på én gang. Når vi ganger et signal med $\cos(at)$, får vi to kopier av spekteret (fane 4.1). Den ene kopien er flyttet `a` mot høyre og den andre `a` mot venstre, og hver av dem har vekten en halv. Signalet er $e^{-|t|}$ med transformen $F(\omega)=2/(1+\omega^2)$. Parameteren `w` er en NumPy-array med vinkelfrekvenser, og `a` er et tall. Returner en NumPy-array med verdiene
$$
\frac{F(w-a)+F(w+a)}{2},
$$
ett tall for hver vinkelfrekvens i `w`. Du trenger ingen løkke. Når `w` er en array, er `w-a` en ny array der `a` er trukket fra hvert tall, og `(w-a)**2` kvadrerer hvert tall. Du kan lage en hjelpefunksjon `F` inne i `modulert`, slik som i kodevinduet i fane 4.1, eller skrive ut uttrykket for $F$ to ganger. For eksempel skal `modulert(np.array([0, 2]), 2)` gi en array med tallene $(F(-2)+F(2))/2=0{,}4$ og $(F(0)+F(4))/2\approx1{,}0588$.

```{.py-exercise}
#| label: fourier-convolution-modulated-spectrum
#| caption: To kopier av spekteret
#| task: "Fullfør modulert(w, a), som regner ut spekteret etter modulasjon for mange vinkelfrekvenser på én gang. Når vi ganger et signal med cos(at), får vi to kopier av spekteret (fane 4.1). Den ene kopien er flyttet a mot høyre og den andre a mot venstre, og hver av dem har vekten en halv. Signalet er e^(-|t|) med transformen F(ω) = 2/(1+ω²). Parameteren w er en NumPy-array med vinkelfrekvenser, og a er et tall. Returner en NumPy-array med verdiene (F(w-a) + F(w+a))/2, ett tall for hver vinkelfrekvens i w. Du trenger ingen løkke. Når w er en array, er w-a en ny array der a er trukket fra hvert tall, og (w-a)**2 kvadrerer hvert tall. Du kan lage en hjelpefunksjon F inne i modulert, slik som i kodevinduet i fane 4.1, eller skrive ut uttrykket for F to ganger. For eksempel skal modulert(np.array([0, 2]), 2) gi en array med tallene (F(-2) + F(2))/2 = 0,4 og (F(0) + F(4))/2 ≈ 1,0588."
import numpy as np

def modulert(w, a):
    # Regn ut kopien som er flyttet a mot høyre, F(w-a), for hele arrayen.
    # Regn ut kopien som er flyttet a mot venstre, F(w+a).
    # Returner gjennomsnittet av de to kopiene.
    pass

## TESTS ##
check(modulert(__import__('numpy').array([0, 2]), 2), (0.4, 1.0588235294117647), 'Cosinus gir to kopier, flyttet a mot høyre og a mot venstre, og hver har vekten 1/2.')
check(__import__('numpy').shape(modulert(__import__('numpy').linspace(-12, 12, 1201), 6)), (1201,), '`modulert(np.linspace(-12, 12, 1201), 6)` skal gi 1201 tall, ett for hver vinkelfrekvens i `w`. Regn med hele arrayen på én gang.')
check(modulert(__import__('numpy').array([6, -6, 0]), 6), (1.006896551724138, 1.006896551724138, 0.05405405405405406), 'Ved w = a er argumentene i de to kopiene 0 og 2a. Ved w = −a er de −2a og 0.')
check(modulert(__import__('numpy').array([0.3]), 1.2), (0.8601784955376116,), 'Ikke rund av svaret.')
check(modulert(__import__('numpy').array([1, 3]), 0), (1, 0.2), 'Med a = 0 flyttes ingenting, og du skal få F(w) tilbake.')

## RIGHT ##
import numpy as np

def modulert(w, a):
    hoyre = 2/(1+(w-a)**2)
    venstre = 2/(1+(w+a)**2)
    return (hoyre+venstre)/2

## WRONG ##
import numpy as np

def modulert(w, a):
    return 2/(1+(w-a)**2)
```
#### 3. Transformen til de deriverte

Fullfør `derivasjoner(w, F, n)`, som lager en tabell over transformene til $f, f', f'', \dots, f^{(n)}$ ved én vinkelfrekvens. Hver gang vi deriverer et signal, ganges transformen med $j\omega$. Det er derivasjonsregelen i fane 4.6. Du får vinkelfrekvensen `w`, transformverdien `F` til $f$ ved denne frekvensen og et helt tall `n` $\ge 0$. Returner en liste med `n+1` tall. Det første tallet er `F`, og hvert nye tall er det forrige ganget med $jw$. I Python skrives $j$ som `1j`, så $jw$ er `1j*w`. Bruk en `for`-løkke med `range(n)` og `append`. For eksempel skal `derivasjoner(2, 3, 2)` gi `[3, 6j, -12]`, fordi $2j\cdot3=6j$ og $2j\cdot6j=-12$.

```{.py-exercise}
#| label: fourier-convolution-derivative-transforms
#| caption: Transformen til de deriverte
#| task: "Fullfør derivasjoner(w, F, n), som lager en tabell over transformene til f, f', f'', ..., f^(n) ved én vinkelfrekvens. Hver gang vi deriverer et signal, ganges transformen med jω. Det er derivasjonsregelen i fane 4.6. Du får vinkelfrekvensen w, transformverdien F til f ved denne frekvensen og et helt tall n ≥ 0. Returner en liste med n+1 tall. Det første tallet er F, og hvert nye tall er det forrige ganget med jw. I Python skrives j som 1j, så jw er 1j*w. Bruk en for-løkke med range(n) og append. For eksempel skal derivasjoner(2, 3, 2) gi [3, 6j, -12], fordi 2j·3 = 6j og 2j·6j = -12."
def derivasjoner(w, F, n):
    # Lag en liste som bare inneholder F.
    # Gjenta n ganger: gang det siste tallet med jw og legg svaret til i listen.
    # Returner listen.
    pass

## TESTS ##
check(derivasjoner(2, 3, 2), (3 + 0j, 6j, -12 + 0j), 'Hver derivasjon ganger med jω, og j·j = -1.')
check(__import__('numpy').shape(derivasjoner(1, 1, 4)), (5,), '`derivasjoner(1, 1, 4)` skal gi en liste med 5 tall: transformen til f og til de fire første deriverte.')
check(derivasjoner(-1.5, 2.5, 3), (2.5 + 0j, -3.75j, -5.625 + 0j, 8.4375j), 'Her er jw = -1.5j.')
check(derivasjoner(3, 1.2345, 0), (1.2345 + 0j,), 'Med n = 0 deriverer vi ikke, så listen skal bare inneholde F.')
check(derivasjoner(1.1, 0.25, 3), (0.25 + 0j, 0.275j, -0.3025 + 0j, -0.33275j), 'Ikke rund av tallene.')

## RIGHT ##
def derivasjoner(w, F, n):
    verdi = F
    verdier = [verdi]
    for k in range(n):
        verdi = verdi*1j*w
        verdier.append(verdi)
    return verdier

## WRONG ##
def derivasjoner(w, F, n):
    verdi = F
    verdier = [verdi]
    for k in range(n):
        verdi = verdi*w
        verdier.append(verdi)
    return verdier
```
#### 4. Når pulsen er over

Rett `avlesning(t, start, slutt)`. Funksjonen skal regne ut hva måleren i fane 4.4 viser ved tiden `t`, og returnere det som et tall. Måleren har impulsresponsen $g(t)=u(t)e^{-t}$, og inngangen er en puls med høyde 1 fra `start` til `slutt`. Avlesningen er integralet av $e^{\lambda-t}$ over de $\lambda$ der pulsen virker og $\lambda\le t$. Fra en nedre grense $a$ til en øvre grense $b$ er dette integralet $e^{b-t}-e^{a-t}$. Koden bruker nedre grense `start` og øvre grense `t`. Det stemmer før og under pulsen. Men etter `slutt` fortsetter avlesningen å vokse, som om pulsen aldri tok slutt. For eksempel gir `avlesning(2, -1, 1)` nå omtrent 0,950, men svaret skal være $(1-e^{-2})e^{-1}\approx0{,}318$, som formelen i fane 4.4 gir. Rett den øvre grensen. Den skal være `t` mens pulsen varer og `slutt` etterpå, altså den minste av de to. Python-funksjonen `min(x, y)` gir det minste av to tall.

```{.py-exercise}
#| label: fourier-convolution-meter-reading
#| caption: Når pulsen er over
#| task: "Rett avlesning(t, start, slutt). Funksjonen skal regne ut hva måleren i fane 4.4 viser ved tiden t, og returnere det som et tall. Måleren har impulsresponsen g(t) = u(t)e^(-t), og inngangen er en puls med høyde 1 fra start til slutt. Avlesningen er integralet av e^(λ-t) over de λ der pulsen virker og λ ≤ t. Fra en nedre grense a til en øvre grense b er dette integralet e^(b-t) - e^(a-t). Koden bruker nedre grense start og øvre grense t. Det stemmer før og under pulsen. Men etter slutt fortsetter avlesningen å vokse, som om pulsen aldri tok slutt. For eksempel gir avlesning(2, -1, 1) nå omtrent 0,950, men svaret skal være (1-e^(-2))e^(-1) ≈ 0,318, som formelen i fane 4.4 gir. Rett den øvre grensen. Den skal være t mens pulsen varer og slutt etterpå, altså den minste av de to. Python-funksjonen min(x, y) gir det minste av to tall."
import math

def avlesning(t, start, slutt):
    # Grensene for integralet over lambda
    nedre = start
    ovre = t
    # Før pulsen har måleren ikke fått noe bidrag.
    if ovre <= nedre:
        return 0
    return math.exp(ovre - t) - math.exp(nedre - t)

print(avlesning(2, -1, 1))

## TESTS ##
check(avlesning(2, -1, 1), 0.3180923728035784, 'Etter at pulsen er over, kommer det ingen nye bidrag, så integralet skal stoppe ved λ = slutt.')
all((check(avlesning(t, -1, 1), r, 'Før pulsen skal avlesningen være 0, og under pulsen 1 - e^(start - t). For eksempel skal `avlesning(0, -1, 1)` gi omtrent 0.6321.') for t, r in ((-2, 0), (0, 0.6321205588285577), (1, 0.8646647167633873))))
all((check(avlesning(t, 2, 4), r, 'En puls fra 2 til 4 er pulsen fra -1 til 1 forsinket 3 sekunder, så avlesningene kommer også 3 sekunder senere.') for t, r in ((3, 0.6321205588285577), (5, 0.3180923728035784))))
all((check(avlesning(t, 0, 1.5), r, 'For en puls fra 0 til 1,5 skal `avlesning(0.4, 0, 1.5)` gi omtrent 0.329680, og `avlesning(2.7, 0, 1.5)` omtrent 0.233989. Ikke rund av svaret.') for t, r in ((0.4, 0.3296799539643607), (2.7, 0.23398869917245227))))
all((check(avlesning(t, 0, 0.5), r, 'For en kortere puls fra 0 til 0,5 skal `avlesning(0.25, 0, 0.5)` gi 1 - e^(-0.25), omtrent 0.2212, og `avlesning(1.5, 0, 0.5)` skal gi e^(-1) - e^(-1.5), omtrent 0.1447.') for t, r in ((0.25, 0.22119921692859512), (1.5, 0.14474928102301252))))

## RIGHT ##
import math

def avlesning(t, start, slutt):
    nedre = start
    ovre = min(t, slutt)
    if ovre <= nedre:
        return 0
    return math.exp(ovre - t) - math.exp(nedre - t)

print(avlesning(2, -1, 1))

## WRONG ##
import math

def avlesning(t, start, slutt):
    nedre = start
    ovre = slutt
    if ovre <= nedre:
        return 0
    return math.exp(ovre - t) - math.exp(nedre - t)

print(avlesning(2, -1, 1))
```
#### 5. Avlesninger fra en sum

Rett `maalerkurve(tider, N)`. Funksjonen skal regne ut avlesningene til måleren i fane 4.4 med en sum, slik som i det siste kodevinduet der, og returnere en liste med én avlesning for hver tid i listen `tider`. Pulsen har høyde 1 fra $-1$ til 1, og impulsresponsen er $g(t)=u(t)e^{-t}$. Pulsen deles i `N` like brede biter med bredde $2/N$, og arrayen `s` inneholder midtpunktene $\lambda$. For en avlesningstid $t$ gir hvert midtpunkt med $\lambda\le t$ bidraget $e^{\lambda-t}$ ganger bredden. Avlesningen er summen av disse bidragene. Nå blir den første avlesningen riktig, men de neste blir for store. For eksempel gir `maalerkurve([1, 2], 40)` nå omtrent `[0.8646, 1.1826]`, men svaret skal være omtrent `[0.8646, 0.3181]`. Hver avlesning er en egen sum. Rett programmet slik at summen starter på null for hver ny tid `t`.

```{.py-exercise}
#| label: fourier-convolution-meter-curve
#| caption: Avlesninger fra en sum
#| task: "Rett maalerkurve(tider, N). Funksjonen skal regne ut avlesningene til måleren i fane 4.4 med en sum, slik som i det siste kodevinduet der, og returnere en liste med én avlesning for hver tid i listen tider. Pulsen har høyde 1 fra -1 til 1, og impulsresponsen er g(t) = u(t)e^(-t). Pulsen deles i N like brede biter med bredde 2/N, og arrayen s inneholder midtpunktene λ. For en avlesningstid t gir hvert midtpunkt med λ ≤ t bidraget e^(λ-t) ganger bredden. Avlesningen er summen av disse bidragene. Nå blir den første avlesningen riktig, men de neste blir for store. For eksempel gir maalerkurve([1, 2], 40) nå omtrent [0.8646, 1.1826], men svaret skal være omtrent [0.8646, 0.3181]. Hver avlesning er en egen sum. Rett programmet slik at summen starter på null for hver ny tid t."
import numpy as np

def maalerkurve(tider, N):
    bredde = 2/N
    s = -1 + (np.arange(N) + 0.5)*bredde   # midtpunktene lambda
    svar = []
    total = 0
    for t in tider:
        for lam in s:
            if lam <= t:
                total = total + np.exp(lam - t)*bredde
        svar.append(total)
    return svar

print(np.round(maalerkurve([1, 2], 40), 4))

## TESTS ##
check(maalerkurve([1, 2], 40), (0.864574654089174, 0.3180592405973183), 'Hver avlesning er en egen sum over midtpunktene λ, og den summen skal starte på 0 for hver ny tid.')
check(__import__('numpy').shape(maalerkurve([-2, 0, 1, 2, 3], 40)), (5,), '`maalerkurve([-2, 0, 1, 2, 3], 40)` skal gi en liste med 5 avlesninger, én for hver tid i `tider`.')
all((check(maalerkurve(tider, 40), r, 'Før pulsen skal avlesningen være 0, og `maalerkurve([0.5], 40)` skal gi omtrent [0.7768].') for tider, r in (([-2, -1.5], (0, 0)), ([0.5], (0.7767889218102343,)))))
check(maalerkurve([0.5, 0.5], 40), (0.7767889218102343, 0.7767889218102343), 'Samme tid to ganger skal gi samme avlesning to ganger.')
check(maalerkurve([-0.5, 0, 0.5], 20), (0.39330544253376637, 0.6318572520623409, 0.7765462384713497), 'Under pulsen vokser avlesningen.')
check(maalerkurve([2, 3, 4], 40), (0.3180592405973183, 0.11700745569035481, 0.04304463741226003), 'Etter pulsen blir avlesningen omtrent e^(-1) ≈ 0,37 ganger så stor for hvert sekund.')

## RIGHT ##
import numpy as np

def maalerkurve(tider, N):
    bredde = 2/N
    s = -1 + (np.arange(N) + 0.5)*bredde
    svar = []
    for t in tider:
        total = 0
        for lam in s:
            if lam <= t:
                total = total + np.exp(lam - t)*bredde
        svar.append(total)
    return svar

print(np.round(maalerkurve([1, 2], 40), 4))

## WRONG ##
import numpy as np

def maalerkurve(tider, N):
    bredde = 2/N
    s = -1 + (np.arange(N) + 0.5)*bredde
    svar = []
    for t in tider:
        for lam in s:
            total = 0
            if lam <= t:
                total = total + np.exp(lam - t)*bredde
        svar.append(total)
    return svar

print(np.round(maalerkurve([1, 2], 40), 4))
```
### 6. Feilsøking – En måler som reagerer for tidlig {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet regner ut avlesningen til måleren i fane 4.4 når pulsen har høyde 1 fra tiden -1 til 1. Før pulsen starter, skal avlesningen være 0. Når pulsen slutter ved tiden 1, skal den være omtrent 0,865, og ved tiden 2 omtrent 0,318. Utskriften viser i stedet utslag før pulsen starter og 0 etter at den er over. Finn feilen og rett den. Kjør også med tiden 3 i listen. Da skal avlesningen være omtrent 0,117.

```{.pyodide-python}
#| label: fourier-convolution-debug
#| task: "Programmet regner ut avlesningen til måleren i fane 4.4 når pulsen har høyde 1 fra tiden -1 til 1. Før pulsen starter, skal avlesningen være 0. Når pulsen slutter ved tiden 1, skal den være omtrent 0,865, og ved tiden 2 omtrent 0,318. Utskriften viser i stedet utslag før pulsen starter og 0 etter at den er over. Finn feilen og rett den. Kjør også med tiden 3 i listen. Da skal avlesningen være omtrent 0,117. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: python-debugging
# Feilsøking. Startkoden har én feil.
import numpy as np

def impulsrespons(t):
    return np.where(t >= 0, np.exp(-t), 0)

antall = 2000
delbredde = 2/antall
stottider = -1 + (np.arange(antall)+0.5)*delbredde
for lesetid in [-2, 0, 1, 2]:
    bidragene = impulsrespons(stottider - lesetid)
    print("Tid", lesetid, "  Avlesning", round(sum(bidragene)*delbredde, 3))
```
