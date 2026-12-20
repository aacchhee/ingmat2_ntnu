I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. I oppgave 6 drar du hvert sted til riktig kolonne etter om det blir varmere, blir kaldere eller har uendret temperatur. Hver oppgave kjøres for seg.

#### 1. Sjekk varmeligningen

Her sjekker du om et forslag til løsning oppfyller varmeligningen $u_t=\kappa u_{xx}$, som i fane 1.3. Du har derivert forslaget for hånd og kjenner tallene `ut` for $u_t$ og `uxx` for $u_{xx}$. Fullfør `rest(ut, uxx, kappa)` slik at den returnerer venstre side minus høyre side, altså `ut` minus `kappa` ganger `uxx`, som et tall. Er resten 0, er de to sidene like. Her er `kappa` temperaturledningstallet $\kappa>0$ i cm²/s. For eksempel gir forslaget $u=20+x^2+3t$ fra fane 1.3 at $u_t=3$ og $u_{xx}=2$. Med $\kappa=1$ skal `rest(3, 2, 1)` gi 1, så dette forslaget er ingen løsning.

```{py-exercise}
#| label: pde-g24-readings-rest
#| caption: Sjekk varmeligningen
#| task: "Her sjekker du om et forslag til løsning oppfyller varmeligningen u_t = κ u_xx, som i fane 1.3. Du har derivert forslaget for hånd og kjenner tallene ut for u_t og uxx for u_xx. Fullfør rest(ut, uxx, kappa) slik at den returnerer venstre side minus høyre side, altså ut minus kappa ganger uxx, som et tall. Er resten 0, er de to sidene like. Her er kappa temperaturledningstallet κ > 0 i cm²/s. For eksempel gir forslaget u = 20 + x² + 3t fra fane 1.3 at u_t = 3 og u_xx = 2. Med κ = 1 skal rest(3, 2, 1) gi 1, så dette forslaget er ingen løsning."
def rest(ut, uxx, kappa):
    # Regn ut venstre side minus høyre side i varmeligningen.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(rest(3, 2, 1)), "Venstre side er ut, og høyre side er kappa ganger uxx. Trekk høyre side fra venstre side. `rest(3, 2, 1)` skal gi 1, som forslaget med 3t i fane 1.3."
assert all((lambda resultat, fasit: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - fasit) < 1e-8)(rest(ut, uxx, kappa), 0) for ut, uxx, kappa in ((2, 2, 1), (0.5, 2, 0.25), (0, 0, 1))), "Når forslaget er en løsning, er de to sidene like, og resten skal bli 0. For eksempel skal `rest(2, 2, 1)` og `rest(0.5, 2, 0.25)` gi 0."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(rest(1, 2, 0.25)), "Husk å gange uxx med kappa. `rest(1, 2, 0.25)` skal gi 1 - 0.25*2 = 0.5. Venstre side er størst, så resten er positiv."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-5)) < 1e-8)(rest(-1, 2, 2)), "Når høyre side er størst, er resten negativ. `rest(-1, 2, 2)` skal gi -1 - 2*2 = -5."

## RIGHT ##
def rest(ut, uxx, kappa):
    return ut - kappa*uxx

## WRONG ##
def rest(ut, uxx, kappa):
    return ut + kappa*uxx
```
#### 2. Temperaturen langs staven

Her regner du ut temperaturen langs hele staven ved ett tidspunkt, som i fane 1.4. Staven er 4 cm lang, endene holdes på 20 °C, $\kappa=0{,}25$ cm²/s og $k=\pi/4$ cm⁻¹. Den analytiske løsningen er

$$
u(x,t)=20+40e^{-\kappa k^2t}\sin(kx).
$$

Fullfør `profil(t, n)` slik at den returnerer en NumPy-array med temperaturene i $n$ punkter $x$ fra 0 til 4 cm ved tiden $t$ sekunder. Lag punktene med `np.linspace(0, 4, n)`. Regn så ut $u$ i alle punktene på én gang med `np.exp` og `np.sin`, som i koden i fane 1.4. Da trenger du ingen løkke. Her er $t\ge 0$, og $n\ge 2$ er et helt tall. For eksempel gir `np.linspace(0, 4, 3)` punktene 0, 2 og 4 cm. Ved $t=0$ er $e^0=1$, så `profil(0, 3)` skal gi `[20, 60, 20]`. Små avrundingsfeil, som `20.000000000000004` i stedet for 20, gjør ingenting.

```{py-exercise}
#| label: pde-g24-readings-profil
#| caption: Temperaturen langs staven
#| task: "Her regner du ut temperaturen langs hele staven ved ett tidspunkt, som i fane 1.4. Staven er 4 cm lang, endene holdes på 20 °C, κ = 0,25 cm²/s og k = π/4 cm⁻¹. Den analytiske løsningen er u(x,t) = 20 + 40 e^(-κ k² t) sin(kx). Fullfør profil(t, n) slik at den returnerer en NumPy-array med temperaturene i n punkter x fra 0 til 4 cm ved tiden t sekunder. Lag punktene med np.linspace(0, 4, n). Regn så ut u i alle punktene på én gang med np.exp og np.sin, som i koden i fane 1.4. Da trenger du ingen løkke. Her er t ≥ 0, og n ≥ 2 er et helt tall. For eksempel gir np.linspace(0, 4, 3) punktene 0, 2 og 4 cm. Ved t = 0 er e^0 = 1, så profil(0, 3) skal gi [20, 60, 20]. Små avrundingsfeil, som 20.000000000000004 i stedet for 20, gjør ingenting."
import numpy as np

def profil(t, n):
    # Lag n punkter fra 0 til 4 cm.
    # Regn ut temperaturen i alle punktene på én gang.
    # Returner arrayen.
    pass

## TESTS ##
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(profil(0, 3), (20, 60, 20)), "Punktene er 0, 2 og 4 cm. Der er sin(kx) lik 0, 1 og 0, og ved t = 0 er e^0 = 1. `profil(0, 3)` skal gi [20, 60, 20]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(profil(64*__import__("math").log(2)/__import__("math").pi**2, 3), (20, 40, 20)), "Etter halveringstiden ln(2)/(κk²) ≈ 4,49 s fra fane 1.4 er midten 40 °C. Har du med både kappa og k**2 i eksponenten? `profil(64*np.log(2)/np.pi**2, 3)` skal gi [20, 40, 20]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(profil(2, 5), [20 + 40*__import__("math").exp(-__import__("math").pi**2*2/64)*__import__("math").sin(__import__("math").pi*j/4) for j in range(5)]), "`profil(2, 5)` skal gi omtrent [20, 40.78, 49.38, 40.78, 20]. Punktene er 0, 1, 2, 3 og 4 cm."
assert all((lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(profil(t, n), [20 + 40*__import__("math").exp(-__import__("math").pi**2*t/64)*__import__("math").sin(__import__("math").pi*j/(n - 1)) for j in range(n)]) for t, n in ((0, 2), (1, 7), (10, 11))), "`profil(t, n)` skal gi n tall, med første punkt i 0 cm og siste i 4 cm. Endene skal alltid ha 20 °C. For eksempel skal `profil(1, 7)` gi 7 tall som begynner og slutter med 20."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(profil(8, 9), [20 + 40*__import__("math").exp(-__import__("math").pi**2*8/64)*__import__("math").sin(__import__("math").pi*j/8) for j in range(9)]), "`profil(8, 9)` skal gi 9 temperaturer med omtrent 31,65 °C i midten. Midten har kjølt seg ned fra 60 °C."

## RIGHT ##
import numpy as np

def profil(t, n):
    kappa = 0.25
    k = np.pi/4
    x = np.linspace(0, 4, n)
    A = 40*np.exp(-kappa*k**2*t)
    return 20 + A*np.sin(k*x)

## WRONG ##
import numpy as np

def profil(t, n):
    kappa = 0.25
    k = np.pi/4
    x = np.linspace(0, 4, n)
    A = 40*np.exp(-kappa*k*t)
    return 20 + A*np.sin(k*x)
```
#### 3. Varmestrømmen langs staven

Her regner du ut varmestrømmen langs staven med Fouriers lov $J=-Ku_x$ fra fane 1.2. Listen `rad` inneholder temperaturene i °C i $n$ punkter med avstand `h` cm, som en rad i tabellen i fane 1.1. Punktene har nummer $j=0, 1, \ldots, n-1$, som plassene i listen. Mellom punkt $j$ og punkt $j+1$ er det et mellomrom. Der er stigningen omtrent $(\text{rad}_{j+1}-\text{rad}_j)/h$, og varmestrømmen i watt er

$$
J_j=-K\,\frac{\text{rad}_{j+1}-\text{rad}_j}{h}.
$$

Fullfør `varmestrom(rad, h, K)` slik at den returnerer en NumPy-array med de $n-1$ tallene $J_0, J_1, \ldots, J_{n-2}$, ett for hvert mellomrom. Lag først en array med $n-1$ nuller med `np.zeros(len(rad) - 1)`. Bruk så en `for`-løkke med `range(len(rad) - 1)`, som gir $j=0, 1, \ldots, n-2$. Sett inn ett tall om gangen med `J[j] = ...`. Her er $h>0$, og $K>0$ er i W·cm/°C. For eksempel skal `varmestrom([60, 35, 22.5, 20, 20], 1, 1)` gi de fire tallene `[25, 12.5, 2.5, 0]`. De tre første tallene er positive fordi temperaturen faller mot høyre. Da strømmer varmen mot høyre. Det siste tallet er 0 fordi temperaturen er lik på begge sider av det siste mellomrommet.

```{py-exercise}
#| label: pde-g24-readings-varmestrom
#| caption: Varmestrømmen langs staven
#| task: "Her regner du ut varmestrømmen langs staven med Fouriers lov J = -K u_x fra fane 1.2. Listen rad inneholder temperaturene i °C i n punkter med avstand h cm, som en rad i tabellen i fane 1.1. Punktene har nummer j = 0, 1, ..., n-1, som plassene i listen. Mellom punkt j og punkt j+1 er det et mellomrom. Der er stigningen omtrent (rad[j+1] - rad[j])/h, og varmestrømmen i watt er J_j = -K (rad[j+1] - rad[j])/h. Fullfør varmestrom(rad, h, K) slik at den returnerer en NumPy-array med de n-1 tallene J_0, J_1, ..., J_(n-2), ett for hvert mellomrom. Lag først en array med n-1 nuller med np.zeros(len(rad) - 1). Bruk så en for-løkke med range(len(rad) - 1), som gir j = 0, 1, ..., n-2. Sett inn ett tall om gangen med J[j] = ... Her er h > 0, og K > 0 er i W·cm/°C. For eksempel skal varmestrom([60, 35, 22.5, 20, 20], 1, 1) gi de fire tallene [25, 12.5, 2.5, 0]. De tre første tallene er positive fordi temperaturen faller mot høyre. Da strømmer varmen mot høyre. Det siste tallet er 0 fordi temperaturen er lik på begge sider av det siste mellomrommet."
import numpy as np

def varmestrom(rad, h, K):
    # Lag en array med én plass for hvert mellomrom.
    # Gå gjennom mellomrommene og regn ut varmestrømmen med Fouriers lov.
    # Returner arrayen.
    pass

## TESTS ##
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(varmestrom([60, 35, 22.5, 20, 20], 1, 1), (25, 12.5, 2.5, 0)), "Fouriers lov har et minus foran K. Temperaturen faller mot høyre, så varmestrømmen skal være positiv eller 0. `varmestrom([60, 35, 22.5, 20, 20], 1, 1)` skal gi fire tall: [25, 12.5, 2.5, 0]."
assert all((lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(varmestrom(rad, h, K), fasit) for rad, h, K, fasit in (([60, 20, 20], 2, 0.5, (10, 0)), ([60, 20], 1, 1, (40,)))), "Med n punkter er det n - 1 mellomrom. `varmestrom([60, 20, 20], 2, 0.5)` skal gi to tall, [10, 0], og `varmestrom([60, 20], 1, 1)` skal gi ett tall, [40]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(varmestrom([20, 30, 50], 0.5, 2), (-40, -80)), "Del forskjellen på avstanden h, og gang med K. Her stiger temperaturen mot høyre, så varmen strømmer mot venstre og J er negativ. `varmestrom([20, 30, 50], 0.5, 2)` skal gi [-40, -80]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(varmestrom([10, 10, 16, 22], 2, 3), (0, -9, -9)), "`varmestrom([10, 10, 16, 22], 2, 3)` skal gi [0, -9, -9]. Der temperaturen er lik på begge sider av et mellomrom, er varmestrømmen 0."

## RIGHT ##
import numpy as np

def varmestrom(rad, h, K):
    J = np.zeros(len(rad) - 1)
    for j in range(len(rad) - 1):
        J[j] = -K*(rad[j+1] - rad[j])/h
    return J

## WRONG ##
import numpy as np

def varmestrom(rad, h, K):
    J = np.zeros(len(rad) - 1)
    for j in range(len(rad) - 1):
        J[j] = K*(rad[j+1] - rad[j])/h
    return J
```
#### 4. Varmere eller kaldere?

Her bruker du energibalansen fra fane 1.2 til å regne ut hvor fort temperaturen endrer seg i hvert punkt. Listen `rad` inneholder temperaturene i °C i punkter med avstand `h` cm, og endene holdes fast. Staven har $K=0{,}5$ W·cm/°C og $C=2$ J/(°C·cm), så $\kappa=K/C=0{,}25$ cm²/s. Med disse tallene stemmer svarene med tabellen i fane 1.1. For et indre punkt $j$ sier energibalansen at

$$
C\,h\,u_t\approx J_\text{inn}-J_\text{ut}.
$$

Her er $J_\text{inn}$ varmestrømmen inn fra venstre, gjennom mellomrommet mellom punkt $j-1$ og $j$. $J_\text{ut}$ er varmestrømmen ut til høyre, gjennom mellomrommet mellom punkt $j$ og $j+1$. Begge regnes ut med Fouriers lov, som i oppgave 3. `endring_per_sekund(rad, h)` skal returnere en NumPy-array med $u_t$ i °C/s i alle punktene, med 0 i de to endene.

Startkoden gir feil svar. Profilen `[60, 50, 40, 30, 20]` er en rett linje. Likevel gir `endring_per_sekund([60, 50, 40, 30, 20], 1)` nå `[0, 2.5, 2.5, 2.5, 0]`, så alle de indre punktene blir varmere. Men når profilen er en rett linje, strømmer like mye varme ut av hvert punkt som inn, og temperaturen står stille (fane 1.3). Svaret skal være `[0, 0, 0, 0, 0]`. Rett løkken slik at den bruker hele energibalansen. Sjekk med tabellen i fane 1.1: `endring_per_sekund([60, 30, 20, 20, 20], 1)` gir nå `[0, 7.5, 2.5, 0, 0]`, men skal gi `[0, 5, 2.5, 0, 0]`. Det er endringen fra 1 s til 2 s i tabellen.

```{py-exercise}
#| label: pde-g24-readings-endring-per-sekund
#| caption: Varmere eller kaldere?
#| task: "Her bruker du energibalansen fra fane 1.2 til å regne ut hvor fort temperaturen endrer seg i hvert punkt. Listen rad inneholder temperaturene i °C i punkter med avstand h cm, og endene holdes fast. Staven har K = 0,5 W·cm/°C og C = 2 J/(°C·cm), så κ = K/C = 0,25 cm²/s. Med disse tallene stemmer svarene med tabellen i fane 1.1. For et indre punkt j sier energibalansen at C h u_t ≈ J_inn - J_ut. Her er J_inn varmestrømmen inn fra venstre, gjennom mellomrommet mellom punkt j-1 og j. J_ut er varmestrømmen ut til høyre, gjennom mellomrommet mellom punkt j og j+1. Begge regnes ut med Fouriers lov, som i oppgave 3. endring_per_sekund(rad, h) skal returnere en NumPy-array med u_t i °C/s i alle punktene, med 0 i de to endene. Startkoden gir feil svar. Profilen [60, 50, 40, 30, 20] er en rett linje. Likevel gir endring_per_sekund([60, 50, 40, 30, 20], 1) nå [0, 2.5, 2.5, 2.5, 0], så alle de indre punktene blir varmere. Men når profilen er en rett linje, strømmer like mye varme ut av hvert punkt som inn, og temperaturen står stille (fane 1.3). Svaret skal være [0, 0, 0, 0, 0]. Rett løkken slik at den bruker hele energibalansen. Sjekk med tabellen i fane 1.1: endring_per_sekund([60, 30, 20, 20, 20], 1) gir nå [0, 7.5, 2.5, 0, 0], men skal gi [0, 5, 2.5, 0, 0]. Det er endringen fra 1 s til 2 s i tabellen."
import numpy as np

def endring_per_sekund(rad, h):
    K = 0.5  # W·cm/°C
    C = 2    # J/(°C·cm)
    n = len(rad)
    endring = np.zeros(n)  # Endene holdes fast. Der blir endringen 0.
    for j in range(1, n - 1):
        J_inn = -K*(rad[j] - rad[j-1])/h  # Varmestrøm inn fra venstre
        endring[j] = J_inn/(C*h)
    return endring

## TESTS ##
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(endring_per_sekund([60, 30, 20, 20, 20], 1), (0, 5, 2.5, 0, 0)), "Energibalansen er C*h*u_t = J_inn - J_ut. Ved 1 cm strømmer 15 W inn fra venstre og 5 W ut til høyre. `endring_per_sekund([60, 30, 20, 20, 20], 1)` skal gi [0, 5, 2.5, 0, 0], som endringen fra 1 s til 2 s i tabellen."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(endring_per_sekund([60, 50, 40, 30, 20], 1), (0, 0, 0, 0, 0)), "Når profilen er en rett linje, strømmer like mye varme ut av hvert punkt som inn, så ingen punkter endrer temperatur. `endring_per_sekund([60, 50, 40, 30, 20], 1)` skal gi [0, 0, 0, 0, 0]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(endring_per_sekund([20, 40, 20], 2), (0, -2.5, 0)), "Et varmt punkt mister varme til begge sider og blir kaldere. `endring_per_sekund([20, 40, 20], 2)` skal gi [0, -2.5, 0]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(endring_per_sekund([20, 10, 10, 20], 0.5), (0, 10, 10, 0)), "Avstanden h er med både i Fouriers lov og i C*h. `endring_per_sekund([20, 10, 10, 20], 0.5)` skal gi [0, 10, 10, 0]: begge de kalde punktene får varme fra en varmere nabo."
assert all((lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(endring_per_sekund(rad, h), fasit) for rad, h, fasit in (([60, 20, 20, 20, 20], 1, (0, 10, 0, 0, 0)), ([60, 20, 20], 2, (0, 2.5, 0)), ([20, 20, 20], 1, (0, 0, 0)))), "I endene skal svaret alltid være 0. `endring_per_sekund([60, 20, 20, 20, 20], 1)` skal gi [0, 10, 0, 0, 0], som endringen fra 0 s til 1 s i tabellen, og `endring_per_sekund([60, 20, 20], 2)` skal gi [0, 2.5, 0]."

## RIGHT ##
import numpy as np

def endring_per_sekund(rad, h):
    K = 0.5  # W·cm/°C
    C = 2    # J/(°C·cm)
    n = len(rad)
    endring = np.zeros(n)  # Endene holdes fast. Der blir endringen 0.
    for j in range(1, n - 1):
        J_inn = -K*(rad[j] - rad[j-1])/h  # Varmestrøm inn fra venstre
        J_ut = -K*(rad[j+1] - rad[j])/h  # Varmestrøm ut til høyre
        endring[j] = (J_inn - J_ut)/(C*h)
    return endring

## WRONG ##
import numpy as np

def endring_per_sekund(rad, h):
    K = 0.5  # W·cm/°C
    C = 2    # J/(°C·cm)
    n = len(rad)
    endring = np.zeros(n)  # Endene holdes fast. Der blir endringen 0.
    for j in range(1, n - 1):
        J_inn = -K*(rad[j] - rad[j-1])/h  # Varmestrøm inn fra venstre
        J_ut = -K*(rad[j+1] - rad[j])/h  # Varmestrøm ut til høyre
        endring[j] = (J_ut - J_inn)/(C*h)
    return endring
```
#### 5. Hvor lenge er midten varm?

Her finner du hvor lenge midten av staven holder seg varm, som i fane 1.4 og ukesoppgaven i fane 1.5. Staven er $L$ cm lang, endene holdes på 20 °C, og ved start er temperaturen $20+40\sin(kx)$ med $k=\pi/L$. Med $\kappa=0{,}25$ cm²/s er temperaturen i midten

$$
u(L/2,t)=20+40e^{-\kappa k^2t}.
$$

`tid_til(grense, L)` skal gå gjennom tidene 0; 0,1; 0,2; … sekunder og returnere den første av disse tidene der temperaturen i midten er `grense` grader eller lavere. Svaret er et tall i sekunder. Her er $20<\text{grense}\le 60$, og svaret er under 100 s. For eksempel skal `tid_til(40, 4)` gi 4,5. Det er like etter halveringstiden $\ln(2)/(\kappa k^2)\approx 4{,}49$ s fra fane 1.4. Små avrundingsfeil, som `2.3000000000000007` i stedet for 2,3, gjør ingenting.

Startkoden gir feil svar. Nå gir `tid_til(40, 4)` verdien `None`. Det betyr at løkken går gjennom alle de 1000 rundene uten at `return t` blir kjørt. Følg verdiene av `t` og `midten` gjennom de første rundene i løkken. Husk fra fane 1.4 at bare de innrykkede linjene kjøres på nytt i hver runde. Rett programmet.

```{py-exercise}
#| label: pde-g24-readings-tid-til
#| caption: Hvor lenge er midten varm?
#| task: "Her finner du hvor lenge midten av staven holder seg varm, som i fane 1.4 og ukesoppgaven i fane 1.5. Staven er L cm lang, endene holdes på 20 °C, og ved start er temperaturen 20 + 40 sin(kx) med k = π/L. Med κ = 0,25 cm²/s er temperaturen i midten u(L/2, t) = 20 + 40 e^(-κ k² t). tid_til(grense, L) skal gå gjennom tidene 0; 0,1; 0,2; ... sekunder og returnere den første av disse tidene der temperaturen i midten er grense grader eller lavere. Svaret er et tall i sekunder. Her er 20 < grense ≤ 60, og svaret er under 100 s. For eksempel skal tid_til(40, 4) gi 4,5. Det er like etter halveringstiden ln(2)/(κk²) ≈ 4,49 s fra fane 1.4. Små avrundingsfeil, som 2.3000000000000007 i stedet for 2,3, gjør ingenting. Startkoden gir feil svar. Nå gir tid_til(40, 4) verdien None. Det betyr at løkken går gjennom alle de 1000 rundene uten at return t blir kjørt. Følg verdiene av t og midten gjennom de første rundene i løkken. Husk fra fane 1.4 at bare de innrykkede linjene kjøres på nytt i hver runde. Rett programmet."
import numpy as np

def tid_til(grense, L):
    kappa = 0.25
    k = np.pi/L
    t = 0
    midten = 20 + 40*np.exp(-kappa*k**2*t)
    for steg in range(1000):
        if midten <= grense:
            return t
        t = t + 0.1

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4.5)) < 1e-6)(tid_til(40, 4)), "Temperaturen i midten må regnes ut på nytt hver gang t har fått en ny verdi. `tid_til(40, 4)` skal gi 4.5, like etter halveringstiden 4,49 s fra fane 1.4."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2.3)) < 1e-6)(tid_til(30, 2)), "Fra 60 til 30 grader halveres forskjellen fra 20 grader to ganger. `tid_til(30, 2)` skal gi 2.3."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.2)) < 1e-6)(tid_til(40, 2)), "En kortere stav kjøles raskere ned. `tid_til(40, 2)` skal gi 1.2. Kommer svaret ett steg for sent, må du sjekke rekkefølgen av linjene i løkken."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (10.2)) < 1e-6)(tid_til(40, 6)), "`tid_til(40, 6)` skal gi 10.2. Svaret skal være en av tidene 0; 0,1; 0,2; ... i sekunder, ikke nummeret på runden."
assert all((lambda resultat, fasit: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - fasit) < 1e-6)(tid_til(60, L), 0) for L in (4, 6)), "Ved t = 0 er midten 60 °C. Da er grensen 60 nådd med en gang, og `tid_til(60, 4)` skal gi 0."

## RIGHT ##
import numpy as np

def tid_til(grense, L):
    kappa = 0.25
    k = np.pi/L
    t = 0
    for steg in range(1000):
        midten = 20 + 40*np.exp(-kappa*k**2*t)
        if midten <= grense:
            return t
        t = t + 0.1

## WRONG ##
import numpy as np

def tid_til(grense, L):
    kappa = 0.25
    k = np.pi/L
    t = 0
    for steg in range(1000):
        midten = 20 + 40*np.exp(-kappa*k**2*t)
        t = t + 0.1
        if midten <= grense:
            return t
```
#### 6. Varmere, kaldere eller uendret

Varmeligningen $u_t=\kappa u_{xx}$ med $\kappa>0$ gjelder i det indre av en stav. Avgjør om hvert sted blir varmere, blir kaldere eller har uendret temperatur i øyeblikket.

```{.math-exercise}
#| label: pde-readings-warm-or-cool
#| partial-credit: true
#| tests: |
#|   - name: every place in the right column
#|     answers: {steder: {Varmere: [krum-opp, formel, tabell], Kaldere: [midten, krum-ned], Uendret: [ende, rett]}}
#|     expect: correct
#|   - name: sign of u_x read instead of u_xx
#|     answers: {steder: {Varmere: [krum-ned, formel, tabell], Kaldere: [midten, krum-opp], Uendret: [ende, rett]}}
#|     expect: partial
#|   - name: heat flow and a hot end taken as cooling
#|     answers: {steder: {Varmere: [krum-opp, formel, tabell], Kaldere: [midten, krum-ned, ende, rett], Uendret: []}}
#|     expect: partial
#|   - name: both mistakes together
#|     answers: {steder: {Varmere: [krum-ned, formel, tabell], Kaldere: [midten, krum-opp, ende, rett], Uendret: []}}
#|     expect: wrong
Dra hvert sted til riktig kolonne.

::: {.parsons #steder columns="Varmere|Kaldere|Uendret"}
- midten: Midten av staven fra 1.4, med $u(x,0)=20+40\sin(\pi x/4)$
- krum-opp: Et indre punkt der $u_x<0$ og $u_{xx}>0$
- ende: Venstre ende, som holdes på 60 °C
- formel: Stedet $x=1$ i eksemplet $u(x,t)=20+x^2+2t$ fra 1.3
- krum-ned: Et indre punkt der $u_x>0$ og $u_{xx}<0$
- rett: Et indre punkt når temperaturprofilen er rett, fra 60 °C til 20 °C
- tabell: $x=1$ cm ved $t=1$ s i tabellen fra 1.1
:::
#| answer: {Varmere: [krum-opp, formel, tabell], Kaldere: [midten, krum-ned], Uendret: [ende, rett]}
```

### 7. Feilsøking – Et punkt som flytter seg {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vi følger temperaturen ved 1 cm i tabellen fra 1.1. Programmet skal vise 20, 30 og 35 grader i den rekkefølgen. Hver rad viser alle stedene ved ett tidspunkt. Finn feilen og kontroller også temperaturen ved 2 cm. Den skal først endre seg ved siste tidspunkt.

```{pyodide-python}
#| label: debug-g24-readings
#| task: "Vi følger temperaturen ved 1 cm i tabellen fra 1.1. Programmet skal vise 20, 30 og 35 grader i den rekkefølgen. Hver rad viser alle stedene ved ett tidspunkt. Finn feilen og kontroller også temperaturen ved 2 cm. Den skal først endre seg ved siste tidspunkt. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
tabell = [[60, 20, 20, 20, 20],
          [60, 30, 20, 20, 20],
          [60, 35, 22.5, 20, 20]]
sted = 1
for tid in [0, 1, 2]:
    print(tid, tabell[sted][tid])
```
