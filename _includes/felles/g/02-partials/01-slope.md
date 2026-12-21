### Hvor bratt er det her?

Du står i en bakke. En venn ringer og spør hvor bratt det er det siste stykket fram til deg. Du ser nedover veien. Så oppdager du at vennen kommer på en sti tvers over bakken. Hva svarer du nå?

Finn stedet ditt på kartet og legg en linjal langs stien. Les av høyden på flere steder langs linjalen. Tegner du høyden mot avstanden, får du en **høydeprofil**. Drei linjalen om stedet der du står. Du får en ny profil gjennom det samme punktet. Hvilken vei du går, avgjør hvor bratt det er.

::: {.lesson-jumps}
[Sykkelveien](#bike-slopes) · [Høydeprofil](#east-profile) · [Snu deg](#reverse-direction) · [På skrå](#map-step) · [En rett linje](#straight-line) · [Per meter eller per sekund?](#distance-time)
:::

### Fra kart til høydeprofil {#east-profile}

Vi legger et rutenett over et lite høydedrag. Hver rute har sider på én meter. Tallet $x$ øker østover og $y$ øker nordover. Vi måler også høyden $h$ i meter. Nær toppen beskriver vi høyden med funksjonen

$$
h(x,y)=10-0{,}03x^2-0{,}04y^2.
$$

Du står i $P=(1,1)$. Høyden der er $10-0{,}03-0{,}04=9{,}93$ meter. Gå rett østover. Etter én meter er du ved $(2,1)$. Høyden er nå $10-0{,}12-0{,}04=9{,}84$ meter.

Altså gikk du **9 cm ned** på den første meteren. Det gir en gjennomsnittlig stigning på $-0{,}09$ meter per meter, eller $-9\,\%$. Avstanden måler vi vannrett, slik den ser ut på kartet. Et målebånd som ligger langs bakken, ville vist litt mer.

Men hvor bratt var det **akkurat i starten**? La $s$ være antall meter øst for $P$. Da er $x=1+s$ mens $y$ fortsatt er 1. Setter vi det inn i høydeformelen, får vi en funksjon av bare ett tall,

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

#### Ukesoppgave · Sykkelveien {#bike-slopes}

**Hvilken vei renner vannet?**

Vi går langs kanten av sykkelveien fra uke 1. Se bare på fallet langs kanten. Hvor mange millimeter endrer høyden seg fra første til andre merke? Hva skjer på den andre siden av dammen?

`np.diff(h)` trekker hver høyde fra den neste. Gjett hvor mange svar du får fra fem målinger før du kjører koden.

```{.pyodide-python}
#| label: felles-partials-bike-slopes
#| task: "Bruk fem høyder i mm og avstander i m til å finne stigningen på hvert intervall og hvor vannet samler seg langs kanten. Skill gjennomsnitt fra lokal stigning. Undersøk hva som endres når den midterste høyden øker fra 1000 til 1005 mm."
#| feedback-policy: measurement-study
import numpy as np

x = np.array([0, 1, 2, 3, 4])                 # m
h = np.array([1016, 1004, 1000, 1007, 1024])  # mm
stigning = np.diff(h) / np.diff(x)
print("Stigning (mm/m):", stigning)
```

Tegn en pil for hver meter som viser hvilken vei vannet vil renne hvis veien er rett mellom merkene. Hvor møtes pilene? Kan du bruke noen av stigningstallene som stigning **akkurat** i dette punktet? Begrunn svaret.

Bytt den midterste høyden fra 1000 til 1005. Hvilke to stigningstall endrer seg? Hvor samler vannet seg nå?

### Hva skjer når du snur deg? {#reverse-direction}

I figuren står du i $P$. Vinkelen starter på $0^\circ$ mot øst og øker mot klokka. Den heltrukne kurven viser høydeprofilen. Den stiplede linjen er tangenten ved $s=0$. Nå måles $s$ langs den retningen du velger.

Hvilket fortegn tror du stigningen får når du snur deg mot vest, til $180^\circ$? Prøv så nord, $90^\circ$. Hvilken av de tre veiene går brattest ned fra start?

{{< include /_includes/felles/g/02-partials/explore.html >}}

```{.math-exercise}
#| label: felles-partials-turn-west
Når du går østover, er stigningen ved start $-6\,\%$. Hva er stigningen når du går vestover fra samme sted?
Stigningen er _[6] %.
```

### En tur på skrå {#map-step}

En sti går fra $P=(1,1)$ mot et skilt i $Q=(-2,-3)$. Tegn begge punktene på rutepapir. For å komme til skiltet må du 3 meter vestover og 4 meter sørover. Hvis du går rett mot skiltet, hvor langt er det da?

Tegn først en vannrett strek på arket mot venstre og så en loddrett strek ned. De to strekene står vinkelrett på hverandre. Veien rett fra $P$ til $Q$ er den lange siden i trekanten. **Pytagoras** gir

$$
\text{avstand}^2=3^2+4^2=25,\qquad
\text{avstand}=\sqrt{25}=5\ \text{m}.
$$

Sammenlign skissen din med kartet i koden. Den stiplede veien går først vestover og så sørover. Hvor mange meter sparer du på å gå rett mot skiltet? Kjør koden og følg begge rutene fra $P$ til $Q$.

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
Nå står du ved skiltet og skal tilbake. Fyll inn de to tallene i pilen for én meter mot $P$. Du kan skrive brøker som `2/3`.
$\vec n_{\mathrm{tilbake}}=$ vec[3/5,4/5]
```

### Hvorfor blir det en rett linje? {#straight-line}

Start igjen i $P$. Etter én meter har vi lagt til én kopi av $\vec n$. Vi legger sammen de to $x$-tallene og de to $y$-tallene hver for seg,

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

På kartet går vi rett fram. Kan turen likevel gå både oppover og nedover? Følg stien fra $P$ mot skiltet. Gjett om skiltet ligger høyere eller lavere enn startpunktet før du kjører koden. Her tegner `plot_surface` bakken og `plot` turen oppå den.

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
print("Høyde ved skiltet (m)", hoyde(-2, -3))
```

### Stigningen i en valgt retning

Sett de to koordinatene fra linjen inn i $h$. Nå får vi høydeprofilen langs stien mot skiltet,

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

Tangenten har samme høyde og stigning som profilen ved start. Hva vil den si om høyden ved skiltet? Tegn begge grafene. Bytt så `slutt = 5` til `slutt = 0.1`. Hvorfor er tangenten mer nyttig for et kort steg?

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

### Per meter eller per sekund? {#distance-time}

Du går mot skiltet med en fart på én meter per sekund målt på kartet. En syklist passerer deg i samme retning med fem meter per sekund. Dere er i den samme bakken. Ved $P$ har dere samme stigning, men syklisten vinner høyde fem ganger så fort.

| Hvem | Stigning | Fart på kartet | Høydeendring per sekund ved $P$ |
|---|---:|---:|---:|
| Du | $0{,}10$ m/m | 1 m/s | $0{,}10$ m/s |
| Syklisten | $0{,}10$ m/m | 5 m/s | $0{,}50$ m/s |

Når $t$ måles i sekunder, er syklisten i $P+t(-3,-4)$. Deriverer du høyden langs denne linjen med hensyn på $t$, får du **meter per sekund**. Vil du sammenligne bakker, bruker du en pil med lengde 1 og finner stigningen **per vannrett meter**.

### Prøv selv i x-retningen {#x-direction-exercise}

```{.math-exercise}
#| label: felles-partials-east-speed
En løper passerer $P$ på vei rett østover. Farten på kartet er 3 m/s. Bakken har en stigning på $-6\,\%$ i denne retningen.
Hvor fort endrer høyden seg akkurat da? Husk fortegnet.
Høydeendring per sekund er _[-18] cm/s.
```

::: {.callout-note collapse="true"}
### Slik leser du definisjonen med grenseverdi

For en funksjon $f$ bruker vi også skrivemåten $\partial f/\partial\vec n$. Med $g(s)=f(P+s\vec n)$ blir hele definisjonen

$$
D_{\vec n}f(P)=\frac{\partial f}{\partial\vec n}(P)
=g'(0)=\lim_{s\to 0}\frac{f(P+s\vec n)-f(P)}{s}.
$$

Les brøken først. Telleren er høydeforskjellen, og nevneren er avstanden med fortegn når $\vec n$ har lengde 1. Tegnet $\lim_{s\to 0}$ spør hvilket tall brøken nærmer seg når $s$ kommer stadig nærmere null fra begge sider. Vi bruker hele tiden $s\ne 0$. Hvis sidene gir ulike svar, finnes det ingen slik derivert. Prøv å tegne profilen $g(s)=|s|$ og sammenlign stigningene på hver side av spissen.
:::
