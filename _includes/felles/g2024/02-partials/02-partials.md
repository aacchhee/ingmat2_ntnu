::: {.lesson-jumps}
[Øst og nord](#coordinate-directions) · [Produkter](#constant-factor) · [Sinus](#sine-derivatives) · [To målinger](#slope-measurements)
:::

### Hold én koordinat fast {#coordinate-directions}

Du står i $P=(1,1)$ og ser mot øst. Legger du linjalen rett øst på kartet, følger hele linjalen streken $y=1$. Langs den streken er høyden

$$
h(x,1)=10-0{,}03x^2-0{,}04\cdot 1^2
      =9{,}96-0{,}03x^2.
$$

Her kan $x$ variere fritt. Deriverer vi med hensyn på $x$, får vi $-0{,}06x$. Setter vi så inn $x=1$, får vi $-0{,}06$. Det er de samme $-6\,\%$ som i [høydeprofilen](#east-profile).

Flytt linjalen nordover uten å vri den. På den nye linjen har $y$ en annen verdi. Vi kan like gjerne beholde bokstaven $y$ og behandle den som et fast tall. Når vi endrer $x$, står leddet $-0{,}04y^2$ helt stille.

Vi kaller resultatet den **partiellderiverte med hensyn på $x$**. Vi skriver $h_x$ eller $\frac{\partial h}{\partial x}$. Symbolet $\partial$ minner oss om at vi lar én variabel endre seg om gangen.

Vi kan også gå nordover. Da holder vi $x$ fast. De to partiellderiverte av $h(x,y)=10-0{,}03x^2-0{,}04y^2$ er nettopp de retningsderiverte i de to positive akseretningene.

| Hvilken vei? | Hva holder vi fast? | Stigning |
|---|---|---|
| Øst, $(1,0)$ | $y$ | $h_x=-0{,}06x$ |
| Nord, $(0,1)$ | $x$ | $h_y=-0{,}08y$ |

Her er $h_x$ og $h_y$ **funksjoner**. Først når vi velger et punkt, får vi to tall. Prøv et punkt på den andre siden av toppen.

```{.math-exercise}
#| label: felles-partials-other-side
#| partial-credit: true
#| field-labels: Stigning mot øst i prosent, Stigning mot nord i prosent
I en bakke er høyden $h(x,y)=10-0{,}03x^2-0{,}04y^2$. Alle mål er i meter. $x$ øker mot øst og $y$ mot nord.
Finn stigningen mot øst og mot nord i punktet $(-2,1)$. Svar i prosent og ta med fortegnet.
Mot øst _[12] %
Mot nord _[-8] %
```

### Fast ledd eller fast faktor? {#constant-factor}

I høydeformelen er leddene med $x$ og $y$ skilt fra hverandre. Hva skjer når de to variablene står i samme produkt? Et areal gjør det lett å se hva som endrer seg.

Et rektangel har bredde $x$ meter og lengde $y$ meter. Øk bredden med én meter. Den ekstra stripen får areal $1\cdot y$ kvadratmeter. Øker du i stedet lengden med én meter, får du en stripe med areal $x$ kvadratmeter.

For $A(x,y)=xy$ har vi altså

$$
A_x=y,\qquad A_y=x.
$$

Legg merke til forskjellen mellom $x+y$ og $xy$. Når vi deriverer med hensyn på $x$, faller **leddet** $y$ i summen bort. **Faktoren** $y$ i produktet blir med videre. Setter du $y=7$ først, ser du forskjellen mellom å derivere $x+7$ og $7x$.

Prøv det samme med $f(x,y)=x^2y$. Holder vi $y$ fast, får vi $y$ ganger den deriverte av $x^2$. Holder vi $x$ fast, har vi et fast tall $x^2$ ganger $y$. Dermed er

$$
f_x=2xy,\qquad f_y=x^2.
$$

```{.math-exercise}
#| label: felles-partials-power-product
#| partial-credit: true
#| vars: x, y
#| field-labels: Derivert med hensyn på x, Derivert med hensyn på y
Finn de to partiellderiverte av $p(x,y)=x^3y^2$. Skriv uttrykk med `*` for gange og `^` for potens.
$p_x(x,y)=$ __[3*x**2*y**2]
$p_y(x,y)=$ __[2*x**3*y]
```

### Sinus av et produkt {#sine-derivatives}

I $q(x,y)=\sin(xy)$ ligger produktet $xy$ inni sinus. Her trenger vi kjerneregelen for én variabel. Først deriverer vi sinus og beholder innholdet. Deretter ganger vi med den deriverte av innholdet. Vi fant nettopp de to deriverte av $xy$,

$$
q_x=\cos(xy)\cdot y,\qquad q_y=\cos(xy)\cdot x.
$$

```{.math-exercise}
#| label: felles-partials-sine-slopes
#| partial-credit: true
#| field-labels: Stigning i x-retningen, Stigning i y-retningen
La $q(x,y)=\sin(xy)$ med vinkelen i radianer. Finn stigningen i positiv $x$-retning og positiv $y$-retning i punktet $(1,0)$.
$q_x(1,0)=$ _[0]
$q_y(1,0)=$ _[1]
```

Kontroller svarene ved å se på to snitt gjennom punktet. Hvordan ser kurven ut når du holder $y=0$ fast? Hva kjenner du igjen når du holder $x=1$ fast?

### Stigning fra to målinger {#slope-measurements}

Hittil har vi kunnet derivere en formel. På [sykkelveien](#bike-slopes) har vi bare målte høyder. Hvordan kan vi anslå stigningen langs en linje ut fra slike målinger?

La linjen gå fra vest mot øst, slik at bare $x$ endrer seg. Bruk to målinger like langt øst og vest for punktet. Er avstanden til hver side $\delta$, er det **$2\delta$ mellom målingene**. Vi får da

$$
f_x(x,y)\approx \frac{f(x+\delta,y)-f(x-\delta,y)}{2\delta}.
$$

Vi prøver metoden på $f(x,y)=x^3y$. Da kan vi sammenligne anslaget med den nøyaktige stigningen i $(1,2)$. Deriverer vi med hensyn på $x$, får vi

$$
f_x(1,2)=3\cdot1^2\cdot2=6.
$$

Vi bruker `d` for $\delta$. Vi prøver stegene $0{,}1$, $0{,}01$ og $0{,}001$. Hvilket tror du gir det minste avviket fra 6? Les av størrelsen på steget i første kolonne og anslaget i andre kolonne.

```{.pyodide-python}
#| label: felles-partials-slope-estimate
def f(x, y):
    return x**3*y

x, y = 1, 2
for d in [0.1, 0.01, 0.001]:
    hoyre = f(x + d, y)
    venstre = f(x - d, y)
    print(d, (hoyre - venstre)/(2*d))
```

Endre bare fortegnet til `y`, slik at linjen blir `x, y = 1, -2`. Hva skjer med fortegnet til stigningen? Forklar det med uttrykket for $f_x$.

### Hvilken innstilling betyr mest? {#different-units}

Et transportbånd flytter en pakke. Vi måler lengden $s$ i cm ved ulikt pådrag $p$ og ulik kjøretid $t$. Les av to snitt gjennom midten av tabellen.

| Tid | 45 % | 50 % | 55 % |
|:---|---:|---:|---:|
| 1,9 s | 51 | 57 | 63 |
| 2,0 s | 54 | 60 | 66 |
| 2,1 s | 57 | 63 | 69 |

I midtraden får vi $(66-54)/10=1{,}2$ cm per prosentpoeng. I midtkolonnen får vi $(63-57)/0{,}2=30$ cm/s. Tallene har ulike enheter. Sammenlign i stedet **endringene i cm**. Hva flytter pakken lengst, fem prosentpoeng mer pådrag eller 0,1 sekund ekstra?

```{.pyodide-python}
#| label: felles-partials-belt-increments
per_poeng = (66 - 54) / 10
per_sekund = (63 - 57) / 0.2
ekstra_tid = 0.1
print("Mer pådrag (cm)", per_poeng * 5)
print("Mer tid (cm)", per_sekund * ekstra_tid)
```

Endre bare `ekstra_tid`. Når blir bidragene like store? Prøv så å kombinere to bidrag med motsatt fortegn [på en varm plate](felles-04-taylor.qmd#physical-increments). Vinduet der kan kjøres for seg.

::: {.reading-step title="Gå i dybden · Hva om klokka viser millisekunder?"}
På et transportbånd går en pakke 30 cm lenger for hvert ekstra sekund vi lar båndet gå. Vi bytter til en klokke som viser millisekunder. Hva skjer med tallet 30 nå?

Ett sekund er 1000 millisekunder. På den nye klokka får vi derfor $30/1000=0{,}03$ cm per millisekund. La båndet gå i 100 millisekunder ekstra. Hvor langt kommer pakken?

Med den nye klokka får vi $0{,}03\cdot100=3$ cm. Med den gamle får vi $30\cdot0{,}1=3$ cm. **Begge klokkene gir samme avstand.** Det er derfor vi må vite hvor mye vi skrur på hver innstilling før vi kan sammenligne virkningen.
:::

I [tangentplanet](#direction) legger vi sammen bidragene når begge innstillingene endres samtidig.
