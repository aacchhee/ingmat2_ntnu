### Hvorfor er fortegnet viktig?

Når et signal følger en strøm, kaller vi det **adveksjon**. Ved konstant hastighet $c$ er transportligningen

$$
u_t+c u_x=0.
$$

Vi kan kontrollere en glatt profil $u(x,t)=f(x-ct)$ med kjerneregelen. Sett $z=x-ct$. Da er

$$
u_t=-c f'(z),\quad u_x=f'(z).
$$

De to leddene i ligningen opphever hverandre. På hver rette del av trekanten kan vi sjekke dette på samme måte. Akkurat i knekkene finnes ingen vanlig derivert, men vi kan fortsatt følge hvert punkt med strømmen.

### Hva ser vi hvis vi følger vannet?

Tenk deg at vi slipper en liten måler i vannet ved $x_0$. Ved tiden $t$ er den ved $x(t)=x_0+ct$. I løpet av $\Delta t$ sekunder flytter vi oss $c\Delta t$ meter. I $(x,t)$-planet blir forflytningen $\Delta t\,(c,1)$. Der $u$ er deriverbar, gir [kjerneregelen i 2.4](felles-02-partials.qmd#chain-rule) endringen i fargestyrke per sekund langs banen. Siden $x'(t)=c$, får vi

$$
\begin{aligned}
\frac{d}{dt}u(x(t),t)&=c u_x+u_t\\
&=0.
\end{aligned}
$$

Langs denne banen er altså fargestyrken konstant. Tegner vi banen i et diagram med sted og tid som akser, får vi en rett linje. Den kalles en **karakteristikk**. For å finne fargen i punktet $(x,t)$ følger vi linjen bakover til $t=0$ eller til vi treffer innløpet.

La $c=2$ m/s og se på $x=3$ m etter 2 s. Regner vi oss helt tilbake til start, får vi $3-2\cdot2=-1$ m. Det ligger utenfor røret. Vannet har bare brukt $3/2$ s på å nå måleren. Vi trenger dermed fargestyrken ved innløpet ved tiden $2-3/2=0{,}5$ s.

### Hva ser et fast måleinstrument?

Et instrument ved $x=8$ m står helt stille. Kjør koden og les av når det registrerer farge. Flytt så instrumentet til 6 m.

```{.pyodide-python}
#| label: pde-flow-fixed-sensor
import numpy as np
import matplotlib.pyplot as plt

sted = 8
c = 2
t = np.linspace(0, 5, 201)
farge = np.maximum(0, 1-abs(sted-c*t-2))
fig, ax = plt.subplots()
ax.plot(t, farge)
ax.set(xlabel="Tid (s)", ylabel="Fargestyrke ved måleren")
plt.show()
```

Ved 8 m kommer den fremste kanten etter $2{,}5$ s, toppen etter 3 s og den bakerste kanten etter $3{,}5$ s. Nå er det **tid** langs vannrett akse. I første fane var det **sted**.

::: {.reading-step title="Gå i dybden · Hva om vi begynner å måle et halvt sekund senere?"}
En måler i et rør sjekker fargestyrken én gang i sekundet. Alarmen går hvis verdien er over 0,80. Vi kjenner hele forløpet fra en prøvekjøring. Ved 2 s er styrken 0,60. Den stiger jevnt til 1,00 ved 2,5 s og faller jevnt til 0,60 ved 3 s. Resten av tiden ligger den under alarmgrensen.

Først leser vi av ved hele sekunder. Da ser vi 0,60 både ved 2 s og ved 3 s. Alarmen er stille.

Så starter vi målingene et halvt sekund senere og gjentar den samme prøvekjøringen. Nå treffer vi toppen ved 2,5 s og alarmen går. Vi måler like ofte begge gangene. **Det er tidspunktet for den første avlesningen som avgjør om vi ser toppen.** Ville det hjulpet å lese av fire ganger i sekundet med jevne mellomrom? Ja, styrken er over 0,80 fra like etter 2,25 s til like før 2,75 s. Da får vi minst én avlesning over grensen så lenge måleren er i gang under hele forsøket.
:::
