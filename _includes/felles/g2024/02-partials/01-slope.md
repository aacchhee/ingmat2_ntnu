::: {.lesson-jumps}
[Høydeprofil](#east-profile) · [Snu deg](#reverse-direction) · [Enhetsvektor](#map-step) · [Rett linje](#straight-line) · [Retningsderivert](#slope-profile) · [Fart](#distance-time)
:::

### Fra kart til høydeprofil {#east-profile}

Du står i en bakke. En venn ringer og spør hvor bratt det er det siste stykket fram til deg. Du ser nedover veien. Så oppdager du at vennen kommer på en sti tvers over bakken. Hva svarer du nå?

I [kapittel 1](felles-01-surfaces.qmd#geomatics) sammenlignet vi stier ved å dele høydeforskjellen på den vannrette avstanden. Nå vil vi vite hvor bratt det er akkurat der du står.

Finn stedet ditt på kartet og legg en linjal langs stien. Les av høyden på flere steder langs linjalen. Tegner du høyden mot avstanden, får du en **høydeprofil**. Drei linjalen om stedet der du står. Du får en ny profil gjennom det samme punktet. Hvilken vei du går, avgjør hvor bratt det er.

#### Den første meteren mot øst

Vi legger et rutenett over et lite høydedrag. Hver rute har sider på én meter. Tallet $x$ øker østover og $y$ øker nordover. Vi måler også høyden $h$ i meter. Nær toppen beskriver vi høyden med funksjonen

$$
h(x,y)=10-0{,}03x^2-0{,}04y^2.
$$

Du står i $P=(1,1)$. Høyden der er $10-0{,}03-0{,}04=9{,}93$ meter. Gå rett østover. Etter én meter er du ved $(2,1)$. Høyden er nå $10-0{,}12-0{,}04=9{,}84$ meter.

Altså gikk du **9 cm ned** på den første meteren. Det gir en gjennomsnittlig stigning på $-0{,}09$ meter per meter, eller $-9\,\%$. Avstanden måler vi vannrett, slik den ser ut på kartet. Et målebånd som ligger langs bakken, ville vist litt mer.

#### Stigning i startpunktet

Gjennomsnittet gjelder hele meteren. Hvor bratt var det akkurat i starten? La $s$ være antall meter øst for $P$. Da er $x=1+s$ mens $y$ fortsatt er 1. Setter vi det inn i høydeformelen, får vi en funksjon av bare ett tall,

$$
\begin{aligned}
g(s)&=h(1+s,1)\\
&=10-0{,}03(1+s)^2-0{,}04\\
&=9{,}93-0{,}06s-0{,}03s^2.
\end{aligned}
$$

Se hva som skjer når vi bruker en kortere strekning. For $s\ne 0$ kan vi forkorte med $s$,

$$
\frac{g(s)-g(0)}{s}
=\frac{-0{,}06s-0{,}03s^2}{s}
=-0{,}06-0{,}03s.
$$

| Avstand østover | Gjennomsnittlig stigning |
|---:|---:|
| 1 m | $-9\,\%$ |
| 10 cm | $-6{,}3\,\%$ |
| 1 cm | $-6{,}03\,\%$ |

Jo kortere strekning vi velger, jo nærmere kommer vi $-6\,\%$. Det siste leddet $-0{,}03s$ blir så lite vi vil. Det samme skjer om vi bruker et punkt like vest for $P$, der $s$ er negativ.

Tallet vi nærmer oss fra begge sider, kalles en **grenseverdi**. Her gir det oss stigningstallet til tangenten, den rette linjen som følger profilen tettest ved start. Dette er den deriverte $g'(0)$. Vi kan også finne den med derivasjonsreglene,

$$
g'(s)=-0{,}06-0{,}06s,\qquad g'(0)=-0{,}06.
$$

I [ukesoppgaven om sykkelveien](#bike-slopes) undersøker du hva målinger med én meters mellomrom kan fortelle om fallet langs veien.

### Snu deg i samme punkt {#reverse-direction}

Hold linjalen i ro og gå motsatt vei langs den. Du møter de samme høydene i motsatt rekkefølge. Hva skjer da med stigningen?

```{.math-exercise}
#| label: felles-partials-turn-west
Når du går østover, er stigningen ved start $-6\,\%$. Hva er stigningen når du går vestover fra samme sted?
Stigningen er _[6] %.
```

Prøv i figuren. Du står i $P$. Start mot øst ved $0^\circ$ og drei mot klokka til $180^\circ$, altså vest. Den heltrukne kurven viser høydeprofilen. Den stiplede linjen er tangenten ved $s=0$. Nå måles $s$ langs den retningen du velger.

Prøv også nord, $90^\circ$. Hvilken av de tre veiene går brattest ned fra start?

{{< include /_includes/felles/g2024/02-partials/explore.html >}}

### Én meter på skrå {#map-step}

For å måle stigningen på skrå trenger vi å vite hvor mye både $x$ og $y$ endrer seg for hver meter på kartet.

En sti går fra $P=(1,1)$ mot et skilt i $Q=(-2,-3)$. Tegn begge punktene på rutepapir. For å komme til skiltet må du 3 meter vestover og 4 meter sørover. Vi finner først den vannrette avstanden rett til skiltet.

Tegn først en vannrett strek på arket mot venstre og så en loddrett strek ned. De to strekene står vinkelrett på hverandre. Veien rett fra $P$ til $Q$ er den lange siden i trekanten. **Pytagoras** gir

$$
\text{avstand}^2=3^2+4^2=25,\qquad
\text{avstand}=\sqrt{25}=5\ \text{m}.
$$

```{.math-exercise}
#| label: felles-partials-shortcut
En sti går 3 m vestover og så 4 m sørover til et skilt. En annen sti går rett fra samme startpunkt til skiltet. Alle avstander måles vannrett.
Hvor mye kortere er den rette stien? _[2] m
```

Den stiplede stien i koden følger rutene på kartet. Hvor tror du avstanden mellom stiene er størst? Kjør koden og sammenlign kartet med skissen din.

```{.pyodide-python}
#| label: felles-partials-map-triangle
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(4, 4))
ax.plot([1, -2, -2], [1, 1, -3], "--", label="Langs rutene")
ax.plot([1, -2], [1, -3], "o-", label="Rett mot skiltet")
ax.text(1.1, 1, "P")
ax.text(-2.3, -3, "Q")
ax.set(xlim=(-2.5, 1.5), ylim=(-3.5, 1.5), aspect="equal")
ax.set(xlabel="Øst (m)", ylabel="Nord (m)")
ax.grid()
ax.legend(loc="lower right")
plt.show()
```

#### Fra avstand til enhetsvektor

Vi kan beskrive turen med en pil fra $P$ til $Q$. En slik pil kaller vi en **vektor**. Vi skriver $\vec v=(-3,-4)$. Tallene sier hvor mye $x$ og $y$ endrer seg. Begge er negative fordi vi går vestover og sørover.

Lengden av pilen kalles også **normen**. To streker på hver side av vektoren betyr «finn lengden». Med Pytagoras får vi

$$
\|\vec v\|=\sqrt{(-3)^2+(-4)^2}=5.
$$

Hvordan ser pilen for bare **én meter** ut? Del turen i fem like deler. På hver del går du $3/5$ meter vestover og $4/5$ meter sørover. Pilen for én del er

$$
\vec n=\frac{\vec v}{\|\vec v\|}=\left(-\frac35,-\frac45\right).
$$

Den peker samme vei som $\vec v$ og har lengde $\sqrt{9/25+16/25}=1$. En pil med lengde 1 kalles en **enhetsvektor**. For enhver vektor $\vec v=(a,b)$ kan vi regne ut lengden som $\sqrt{a^2+b^2}$. Er lengden større enn null, kan vi dele begge tallene på den og få en enhetsvektor. Nullvektoren $(0,0)$ har ingen retning.

```{.math-exercise}
#| label: felles-partials-unit-return
#| partial-credit: true
#| vecdir: row
#| field-labels: Endring i x, Endring i y
Du står ved et skilt i $Q=(-2,-3)$ og skal rett mot $P=(1,1)$. Kartkoordinatene er i meter.
Finn enhetsvektoren som viser hvordan $x$ og $y$ endrer seg den første meteren på kartet. Du kan skrive brøker som `2/3`.
$\vec n_{\mathrm{tilbake}}=$ vec[3/5,4/5]
```

### Hvorfor blir det en rett linje? {#straight-line}

Start igjen i $P=(1,1)$ og gå **mot skiltet**. Etter én meter har vi lagt til én kopi av $\vec n=(-3/5,-4/5)$. Vi legger sammen de to $x$-tallene og de to $y$-tallene hver for seg,

$$
P+\vec n=(1-3/5,\ 1-4/5)=(0{,}4,\,0{,}2).
$$

Etter to meter har vi lagt til to kopier av den samme pilen. Fortsett til du kommer til skiltet.

| Antall meter $s$ | Sted | Koordinater |
|---:|:---|:---|
| 0 | $P$ | $(1,1)$ |
| 1 | $P+\vec n$ | $(0{,}4,\,0{,}2)$ |
| 2 | $P+2\vec n$ | $(-0{,}2,\,-0{,}6)$ |
| 5 | $P+5\vec n$ | $(-2,-3)$ |

Hver ny pil peker samme vei som den forrige. Legg pilene etter hverandre, så fortsetter du rett fram. En halv pil gir et punkt midt imellom. Et negativt antall piler tar deg bakover langs samme linje.

I en lærebok kan du møte uttrykket **$\vec x+t\vec n$**. Her er $\vec x$ koordinatene til startpunktet og $t$ forteller hvor mange kopier av pilen vi legger til. Med vår enhetsvektor kan vi bruke avstanden med fortegn, $s$, som dette tallet. Da blir linjen på kartet

$$
P+s\vec n=\left(1-\frac35s,\ 1-\frac45s\right).
$$

På kartet går vi rett fram. Kan turen likevel gå både oppover og nedover?

::: {.reading-step title="Gå i dybden · Tegn stien i terrenget"}

På kartet kjenner vi nå både $x$ og $y$ etter $s$ meter. Setter vi dem inn i $h(x,y)=10-0{,}03x^2-0{,}04y^2$, får vi også høyden.

Gjett om skiltet ligger høyere eller lavere enn startpunktet før du kjører koden. Her tegner `plot_surface` bakken og `plot` turen oppå den.

```{.pyodide-python}
#| label: felles-partials-surface-with-section
import numpy as np
import matplotlib.pyplot as plt

def hoyde(x, y):
    return 10 - 0.03*x**2 - 0.04*y**2

akse = np.linspace(-3.5, 2, 51)
X, Y = np.meshgrid(akse, akse)
s = np.linspace(0, 5, 101)
x = 1 - 3*s/5
y = 1 - 4*s/5

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, hoyde(X, Y), alpha=0.4)
ax.plot(x, y, hoyde(x, y), color="darkred", lw=3)
ax.set(xlabel="Øst (m)", ylabel="Nord (m)", zlabel="Høyde (m)")
plt.show()
print("Høyde ved start og slutt (m)", hoyde(x[0], y[0]), hoyde(x[-1], y[-1]))
```

Bytt `5` i `np.linspace(0, 5, 101)` med `1` for å tegne bare den første meteren av stien. Hvilken vei heller den?
:::

### Den retningsderiverte {#slope-profile}

Vi har beskrevet stien på kartet med én formel. Nå vil vi finne stigningen ved start. Sett de to koordinatene fra linjen inn i høydefunksjonen $h$. Da får vi høydeprofilen langs stien mot skiltet,

$$
\begin{aligned}
g(s)&=h\left(1-\tfrac35s,\ 1-\tfrac45s\right)\\
&=10-0{,}03\left(1-\tfrac35s\right)^2
      -0{,}04\left(1-\tfrac45s\right)^2\\
&=9{,}93+0{,}10s-0{,}0364s^2.
\end{aligned}
$$

Den deriverte er $g'(s)=0{,}10-0{,}0728s$. Ved start er altså stigningen $g'(0)=0{,}10$. Det går **10 % oppover** selv om skiltet ligger lavere enn startpunktet. Denne stigningen i én bestemt retning kalles den **retningsderiverte**. Vi skriver

$$
D_{\vec n}h(P)=g'(0).
$$

Tangenten starter i samme høyde som profilen og fortsetter med den samme stigningen hele veien. Hvor godt kan den forutsi høyden lenger framme?

```{.math-exercise}
#| label: felles-partials-tangent-error
Langs en sti er høyden $g(s)=9{,}93+0{,}10s-0{,}0364s^2$. Tangenten ved start gir anslaget $T(s)=9{,}93+0{,}10s$. Høydene og den vannrette avstanden $s$ måles i meter.
Et skilt står ved $s=5$. Finn anslått høyde minus faktisk høyde ved skiltet. Ta med fortegnet.
$T(5)-g(5)=$ _[91/100] m
```

::: {.reading-step title="Gå i dybden · Sammenlign stien med tangenten"}

Tegn profilen og tangenten. Hvor ser du forskjellen du fant ved skiltet? Bytt så `slutt = 5` til `slutt = 0.1`. Hvorfor er tangenten mer nyttig for et kort steg?

```{.pyodide-python}
#| label: felles-partials-section-tangent
import numpy as np
import matplotlib.pyplot as plt

slutt = 5
s = np.linspace(0, slutt, 101)
profil = 9.93 + 0.10*s - 0.0364*s**2
tangent = 9.93 + 0.10*s

plt.plot(s, profil, label="Sti")
plt.plot(s, tangent, "--", label="Tangent ved start")
plt.xlabel("Vannrett avstand fra P (m)")
plt.ylabel("Høyde (m)")
plt.legend()
plt.show()
```
:::

### Per meter eller per sekund? {#distance-time}

Du går mot skiltet med en fart på én meter per sekund målt på kartet. En syklist passerer deg i samme retning med fem meter per sekund. Dere er i den samme bakken. Ved $P$ har dere samme stigning, men syklisten vinner høyde fem ganger så fort.

| Hvem | Stigning | Fart på kartet | Høydeendring per sekund ved $P$ |
|---|---:|---:|---:|
| Du | $0{,}10$ m/m | 1 m/s | $0{,}10$ m/s |
| Syklisten | $0{,}10$ m/m | 5 m/s | $0{,}50$ m/s |

Når $t$ måles i sekunder, er syklisten i $P+t(-3,-4)$. Deriverer du høyden langs denne linjen med hensyn på $t$, får du **meter per sekund**. Vil du sammenligne bakker, bruker du en pil med lengde 1 og finner stigningen **per vannrett meter**.

#### En løper på vei østover {#x-direction-exercise}

```{.math-exercise}
#| label: felles-partials-east-speed
Du løper rett østover med en vannrett fart på 3 m/s. Der du er nå, er stigningen mot øst $-6\,\%$.
Hvor fort endrer høyden seg akkurat nå? Husk fortegnet.
Høyden endrer seg med _[-18] cm/s.
```

::: {.reading-step title="Gå i dybden · Definisjonen med grenseverdi"}

For en funksjon $f$ bruker vi også skrivemåten $\partial f/\partial\vec n$. Med $g(s)=f(P+s\vec n)$ blir hele definisjonen

$$
D_{\vec n}f(P)=\frac{\partial f}{\partial\vec n}(P)
=g'(0)=\lim_{s\to 0}\frac{f(P+s\vec n)-f(P)}{s}.
$$

Les brøken først. Telleren er høydeforskjellen, og nevneren er avstanden med fortegn når $\vec n$ har lengde 1. Tegnet $\lim_{s\to 0}$ spør hvilket tall brøken nærmer seg når $s$ kommer stadig nærmere null fra begge sider. Vi bruker hele tiden $s\ne 0$. Hvis sidene gir ulike svar, finnes det ingen slik derivert.

Tegn profilen $g(s)=|s|$ og gå i retning av økende $s$. Sammenlign stigningene på hver side av $s=0$. Hva forteller de om tangenten i spissen?
:::

For hver ny retning har vi hittil laget en ny høydeprofil. Snart kan vi regne ut stigningen i alle retninger ved hjelp av bare to tall. Først finner vi [stigningen mot øst og mot nord](#coordinate-directions).
