### Hva hvis vannet bare rekker en halv rute?

Røret har målepunkter med avstand $h$. Vannet beveger seg mot høyre med hastighet $c>0$. I løpet av $\Delta t$ sekunder forflytter det seg $c\Delta t$ meter. Vi må altså se $c\Delta t$ meter **til venstre** for å finne fargen som snart kommer til punkt $i$.

Vi kaller $\nu=c\Delta t/h$ for **couranttallet**. Som i [uke 4](pde-04-rod.qmd#euler) teller $i$ punkter og $j$ tidssteg i $u_i^j$. Hvis $0\leq\nu\leq1$, ligger stedet mellom punkt $i-1$ og punkt $i$. Trekker vi en rett linje mellom de to gamle verdiene, får vi

$$
u_i^{j+1}=(1-\nu)u_i^j+\nu u_{i-1}^j.
$$

For eksempel vil $\nu=0{,}5$ gi gjennomsnittet av verdiene. Ved $\nu=1$ kopierer vi naboen, akkurat som i animasjonen. Dette kalles **oppstrømsmetoden** fordi vi bruker naboen vannet kommer fra.

Vi får den samme formelen fra transportligningen. Bruk en foroverdifferanse i tid og en bakoverdifferanse i rom,

$$
\frac{u_i^{j+1}-u_i^j}{\Delta t}
=-c\frac{u_i^j-u_{i-1}^j}{h}.
$$

Løs for $u_i^{j+1}$ og sammenlign. Når $c<0$, må vi i stedet bruke naboen til høyre og la $\nu=|c|\Delta t/h$.

::: {.reading-step title="Gå i dybden · Hvilken nabo følger strømmen?"}
En topp passerer første måler ved 2 s. Den neste står 6 m lenger mot høyre. Med $c=1{,}5$ m/s går det $6/1{,}5=4$ s. Vi venter toppen ved $2+4=6$ s.

Ta nå ett steg med $h=1$ m og $\Delta t=0{,}2$ s. Naboens vekt er $1{,}5\cdot0{,}2/1=0{,}3$. Fargestyrkene fra venstre er 0,9, 0,5 og 0,1.

- Mot høyre kommer vannet fra venstre. Vi får $0{,}7\cdot0{,}5+0{,}3\cdot0{,}9=0{,}62$.
- Snu strømmen til $-1{,}5$ m/s. Vi får $0{,}35+0{,}3\cdot0{,}1=0{,}38$. Nå går toppen bort fra måleren til høyre.
:::

### To beregninger av samme utslipp

Vi tar et 10 m langt rør, klart vann i innløpet og $c=2$ m/s. Begge beregningene skal stoppe etter 3 s. Prøv først 24 steg og så 12. Den nøyaktige toppen skal være på samme sted i begge forsøkene.

```{.pyodide-python}
#| label: pde-flow-upwind-comparison
import numpy as np
import matplotlib.pyplot as plt

n = 20
m = 24
T = 3
c = 2
x = np.linspace(0, 10, n+1)
h = 10/n
dt = T/m
nu = c*dt/h
print("Couranttall:", nu)

def f(x):
    return np.maximum(0, 1-abs(x-2))

u = f(x)
for steg in range(m):
    ny = u.copy()
    ny[0] = 0
    for i in range(1, n+1):
        ny[i] = (1-nu)*u[i] + nu*u[i-1]
    u = ny

eksakt = f(x-c*T)
print("Høyeste verdi:", max(u))
print("Største feil:", max(abs(u-eksakt)))
fig, ax = plt.subplots()
ax.plot(x, eksakt, "--", label="Nøyaktig")
ax.plot(x, u, "o-", label="Oppstrømsmetoden")
ax.set(xlabel="Sted (m)", ylabel="Fargestyrke")
ax.legend()
plt.show()
```

Med 24 steg regner vi ut et gjennomsnitt på nytt og på nytt. Toppen blir lavere og bredere, selv om modellen sier at vannet ikke blandes. Dette kalles **numerisk diffusjon**. Med 12 steg treffer vi akkurat nabopunktet hver gang. I dette spesielle tilfellet gjengir metoden den nøyaktige løsningen i gitterpunktene.

::: {.reading-step title="Gå i dybden · Hvor mye jevner metoden ut toppen?"}
Den numeriske diffusjonen virker nesten som om vi løste $u_t+cu_x=Du_{xx}$ i stedet for $u_t+cu_x=0$. Leddet $Du_{xx}$ er av samme type som $\kappa u_{xx}$, som jevner ut [den varme flekken](pde-04-rod.qmd#hot-spot) i uke 4. Her er $D=|c|h(1-\nu)/2$, altså $0{,}25$ m²/s med 24 steg og null med 12 steg. Et fargestoff som sprer seg av seg selv i stille vann, har $D$ på omtrent $10^{-9}$ m²/s eller mindre. I et virkelig rør blander vannet seg mer, fordi det strømmer fortere i midten enn ved veggen og danner virvler. En modell for dette får også et ledd med $u_{xx}$. Gjør vi $h$ mindre med samme $\nu$, blir bare den numeriske utjevningen mindre.
:::

### Hvor stort tidssteg kan vi ta?

For $\nu>1$ kommer vannet fra et sted lenger borte enn nærmeste nabo. Vekten $1-\nu$ blir negativ. Prøv å regne ut neste verdi for $u_i^j=1$, $u_{i-1}^j=0$ og $\nu=1{,}2$. Svaret ligger utenfor den fysiske skalaen fra 0 til 1. Stabilitetskravet for denne metoden er

$$
\frac{|c|\Delta t}{h}\leq 1.
$$

Dette er et eksempel på et **CFL-krav**. Sammenlign med [varmeligningen](pde-04-rod.qmd#stability). Hvor mye må det største tillatte tidssteget reduseres i de to metodene når vi halverer $h$?
