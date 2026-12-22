::: {.lesson-jumps}
[Temperatur](#drone-temperature) · [Kjerneregelen](#moving-point) · [Sirkelbane](#circle-path)
:::

Denne fanen er en fordypning. Du kan gå rett til [andrederiverte](#second-derivatives) hvis du vil fortsette med stigningen i bakken.

### Temperatur langs en flyrute {#drone-temperature}

I bakken skilte vi mellom høydeendring per meter og per sekund. Nå bruker vi temperaturgradienten til å finne hvor raskt temperaturen på et termometer endrer seg når vi flytter det.

En drone flyr i fast høyde over et anlegg. Der den er nå, blir lufta $0{,}2$ grader varmere per meter mot øst og $0{,}1$ grader kaldere per meter mot nord. Temperaturen på hvert sted holder seg stabil mens dronen passerer.

Dronen flyr 3 meter østover og 4 meter nordover per sekund. Tror du termometeret om bord viser stigende eller synkende temperatur?

| Bevegelse | Endring per meter | Fart i retningen | Bidrag per sekund |
|---|---:|---:|---:|
| Mot øst | $0{,}2$ °C/m | 3 m/s | $0{,}6$ °C/s |
| Mot nord | $-0{,}1$ °C/m | 4 m/s | $-0{,}4$ °C/s |

Termometeret viser stigende temperatur. Til sammen får vi $0{,}2$ °C/s akkurat nå. Farten er $\sqrt{3^2+4^2}=5$ m/s. Deler vi $0{,}2$ °C/s på 5 m/s, får vi $0{,}04$ °C/m i flyretningen.

### Kjerneregelen langs en kurve {#moving-point}

Dronen kan også svinge. Vi beskriver banen ved å gi posisjonen for hvert tidspunkt $t$. Holder dronen samme høyde, trenger vi bare to koordinater $x(t)$ og $y(t)$.

Kall temperaturen på stedet $(x,y)$ for $f(x,y)$. Temperaturen på termometeret blir da

$$
F(t)=f\big(x(t),y(t)\big).
$$

Først bruker vi tiden til å finne posisjonen. Så bruker vi posisjonen til å finne temperaturen. Vi har satt sammen funksjoner. **Kjerneregelen** sier at vi skal ta med ett bidrag fra hver koordinat som endrer seg. Når temperaturen er en differensierbar funksjon av stedet og banen er deriverbar, får vi

$$
F'(t)=f_x\big(x(t),y(t)\big)x'(t)
     +f_y\big(x(t),y(t)\big)y'(t).
$$

Les formelen som tabellen over. Hver partiellderivert måles i °C/m. Vi ganger den med hastigheten langs den tilhørende aksen i m/s. Da får begge bidragene enheten °C/s.

Hvis høyden $z$ også endrer seg, kommer bidraget $f_z\,z'(t)$ i tillegg. Derfor bruker vi **hele hastighetsvektoren** når vi vil vite endringen per sekund.

```{.math-exercise}
#| label: felles-partials-drone-descent
En drone flyr 3 m/s østover, 4 m/s nordover og 2 m/s nedover. Temperaturen på hvert sted holder seg stabil mens dronen passerer.
Der dronen er nå, blir lufta $0{,}2$ °C varmere per meter østover, $0{,}1$ °C kaldere per meter nordover og $0{,}05$ °C kaldere per meter oppover.
Hvor fort endrer temperaturen på dronens termometer seg akkurat nå? Ta med fortegnet. _[3/10] °C/s
```

### En sirkelbane, to regnemåter {#circle-path}

Når vi kjenner både banen og temperaturen som funksjon av stedet, kan vi kontrollere kjerneregelen ved å regne på to måter.

La dronen fly i en vannrett sirkel med radius én meter. Vi måler $x$ mot øst og $y$ mot nord i meter. Vinkelen øker med én radian per sekund mot klokka. Med $t$ i sekunder er banen

$$
x(t)=\cos t,\qquad y(t)=\sin t.
$$

På denne turen er temperaturen i grader celsius gitt ved $f(x,y)=15+2x^2+y$. Ved $t=0$ er dronen i $(1,0)$ og flyr mot nord. Hvilken av de to partiellderiverte kan da påvirke temperaturen på termometeret akkurat nå?

#### Bruk kjerneregelen langs banen

Først finner vi de to stigningene $f_x=4x$ og $f_y=1$. Så finner vi farten langs hver akse, $x'(t)=-\sin t$ og $y'(t)=\cos t$. Det gir

$$
F'(t)=4\cos t\cdot(-\sin t)+1\cdot\cos t.
$$

#### Sett inn banen først

Vi får $F(t)=15+2\cos^2 t+\sin t$. Bruker vi kjerneregelen for én variabel på $2\cos^2t$, får vi $4\cos t\cdot(-\sin t)$. Den deriverte av $\sin t$ er $\cos t$. Begge måter gir altså samme svar.

Ved $t=0$ bidrar bare bevegelsen nordover, og temperaturen stiger med 1 °C/s. Hva skjer på motsatt side av sirkelen?

```{.math-exercise}
#| label: felles-partials-circle-opposite
En drone flyr langs $x(t)=\cos t$, $y(t)=\sin t$. Posisjonen måles i meter, tiden $t$ i sekunder og vinkelen i radianer. Lufttemperaturen i °C er $f(x,y)=15+2x^2+y$.
Temperaturen som dronen måler, er $F(t)=f(x(t),y(t))$. Hvor fort endrer den seg ved $t=\pi$? Ta med fortegnet.
$F'(\pi)=$ _[-1] °C/s
```

Kjør koden først med `t = 0` og så med `t = pi`. Sammenlign svarene fra formelen og fra to målinger med kort tid imellom. Hvordan forklarer flyretningen forskjellen mellom de to stedene?

```{.pyodide-python}
#| label: felles-partials-circle-temperature
from math import sin, cos, pi

def temperatur(t):
    return 15 + 2*cos(t)**2 + sin(t)

t = 0
d = 0.001
fra_formel = 4*cos(t)*(-sin(t)) + cos(t)
fra_malinger = (temperatur(t + d) - temperatur(t - d))/(2*d)
print("Fra formelen (°C/s)", fra_formel)
print("Fra målingene (°C/s)", fra_malinger)
```

::: {.reading-step title="Gå i dybden · Polarkoordinater og Jacobimatrisen"}

På sirkelbanen er avstanden til sentrum fast, mens vinkelen endrer seg. Tenk deg at en radar i sentrum gir oss nettopp avstand $r$ og vinkel $\theta$. Vi vil vite hvor mye temperaturen endres når vi endrer bare $r$, eller bare $\theta$. Vi bruker polarkoordinatene

$$
x=r\cos\theta,\qquad y=r\sin\theta.
$$

Kall temperaturen uttrykt med de nye koordinatene $T(r,\theta)=f(x,y)$. Vi bruker kjerneregelen to ganger. Først lar vi $r$ variere, så lar vi $\theta$ variere,

$$
\begin{aligned}
T_r &=f_x\cos\theta+f_y\sin\theta,\\
T_\theta &=f_x(-r\sin\theta)+f_y r\cos\theta.
\end{aligned}
$$

I den første linjen er enheten °C/m, i den andre °C per radian. Samler vi de fire faktorene i en tabell, får vi **Jacobimatrisen** for koordinatskiftet,

$$
J=\begin{pmatrix}x_r&x_\theta\\y_r&y_\theta\end{pmatrix}
=\begin{pmatrix}
\cos\theta&-r\sin\theta\\
\sin\theta&r\cos\theta
\end{pmatrix}.
$$

Når vi ganger raden $(f_x,f_y)$ med den første kolonnen, får vi $T_r$. Den andre gir $T_\theta$. Med matriser skriver vi begge linjene samlet som $(T_r,T_\theta)=(f_x,f_y)J$.

For $r>0$ kan vi også gå tilbake ved å gange med den inverse matrisen på høyre side,

$$
(f_x,f_y)=(T_r,T_\theta)
\begin{pmatrix}
\cos\theta&\sin\theta\\
-\sin\theta/r&\cos\theta/r
\end{pmatrix}.
$$

Vi prøver den inverse matrisen på en enklere temperaturmodell som bare avhenger av retningen, $T(r,\theta)=\cos\theta$. Da er $T_r=0$ og $T_\theta=-\sin\theta$. Første kolonne gir $f_x=\sin^2\theta/r$. Den andre gir $f_y=-\sin\theta\cos\theta/r$.
:::
