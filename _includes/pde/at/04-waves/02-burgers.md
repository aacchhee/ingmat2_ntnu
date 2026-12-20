### Lax–Friedrichs-metoden for bevaringslover

Vi går tilbake til én romdimensjon og ser på en fluks som bare avhenger av $u$. Da får vi

$$
u_t + \big( f(u) \big)_x = 0
$$

Når $u$ er glatt, gir kjerneregelen for én variabel $(f(u))_x=f'(u)u_x$. Sammenligner vi med $u_t+a u_x=0$, ser vi at hastigheten langs en karakteristikk er $f'(u)$. Den kan være forskjellig fra stoffets hastighet $v$ i rørmodellen.

Her bruker vi Lax–Friedrichs-metoden. Den gir en enkel oppdatering direkte fra naboverdiene,

$$
u^{i+1}_j = \frac{1}{2}(u^i_{j+1} + u^i_{j-1}) - \frac{k}{2h}\big(f(u^i_{j+1})-f(u^i_{j-1})\big)
$$

Indeksen $i$ angir tid og $j$ posisjon i rommet. Vi lar $k$ være tidssteget og $h$ romsteget. For å velge et stabilt tidssteg bruker vi **CFL-betingelsen**

$$
\frac{k}{h}\max_{u_{\min}\leq w\leq u_{\max}} |f'(w)|\leq 1.
$$

Her må intervallet fra $u_{\min}$ til $u_{\max}$ dekke alle verdiene vi bruker i steget, også ved randen. Den raskeste bølgen skal bevege seg høyst ett romsteg i løpet av ett tidssteg.

### Oppgave om konstant transporthastighet

Sett $f(u)=au$ inn i oppdateringen og i CFL-betingelsen. Får du igjen formelen og kravet til tidssteget fra [3.3 Numerisk transport](pde-03-transport.qmd#numerical-transport)?

### Fluksen i Burgers ligning

Med fluksen $f(u)=u^2/2$ får vi Burgers ligning. En bevart størrelse kan ha begge fortegn. Fra nå av tolker vi $u$ som en hastighet. For eksempel betyr $u=-1$ bevegelse mot venstre. Siden $f'(u)=u$, blir CFL-betingelsen $(k/h)\max |u|\leq 1$.

Så lenge løsningen er glatt, kan vi skrive ligningen som $u_t+u u_x=0$. La $g(x)=u(x,0)$. Langs en bane fra $x_0$ med $x'(t)=u(x(t),t)$ gir kjerneregelen endringen per tidsenhet $u_t+x'(t)u_x=0$. Verdien er altså konstant, lik startverdien $g(x_0)$, og banen er en rett linje

$$
x=x_0+g(x_0)t.
$$

Tegn linjene fra $x_0=0$ og $x_0=1$ når $g(0)=1$ og $g(1)=0$. Hvilken tar igjen den andre? Der linjene møtes, kan ikke én glatt løsning ha begge verdiene. Ved et sprang bruker vi bevaringsformen $u_t+(u^2/2)_x=0$ og den integrerte balansen fra [4.1](#conservation).

Alle tre animasjonene kan kjøres direkte. Vi bruker et stort intervall $[-4,4]$ slik at vi kan studere bølgen rundt sentrum. Vi lar verdiene langt ute på hver side fortsette forbi endepunktene. Disse verdiene brukes som ekstra naboer i den numeriske formelen. De er valgt ut fra startprofilen i hvert forsøk.

**Se først på startprofilen.** Finn linjen med `u0` i hver av fanene 4.3–4.5. Sammenlign den røde startprofilen med den blå kurven. Hva skjer når vi bytter om venstre og høyre verdi i de to siste forsøkene? Du kan la funksjonen som regner ut ett steg, stå uendret.

```{.pyodide-python}
#| label: pde-waves-burgers-flux
import numpy as np
import matplotlib.pyplot as plt

plt.figure(figsize=(6, 4))

def flux_burgers(u):
    """Fluksen f(u) for Burgers ligning."""
    return 0.5 * u**2

# Ett steg med Lax–Friedrichs-metoden for Burgers ligning.
# u: array med løsningen ved tid t (på romgitteret)
# dx: steglengde i rom
# dt: steglengde i tid
# Venstre og høyre er verdiene i ett ekstra punkt på hver side.
def lax_friedrichs_step(u, dx, dt, venstre, hoyre):
    if dx <= 0 or dt <= 0:
        raise ValueError("Velg positive steg i rom og tid.")
    utvidet = np.pad(np.asarray(u, dtype=float), 1, constant_values=(venstre, hoyre))
    # For Burgers ligning er f'(u) = u. Ta med begge de ekstra naboene.
    if dt/dx * np.max(np.abs(utvidet)) > 1 + 1e-12:
        raise ValueError("Velg et mindre tidssteg for Burgers ligning.")
    venstre_nabo, hoyre_nabo = utvidet[:-2], utvidet[2:]
    return ((venstre_nabo + hoyre_nabo)/2
            - dt/(2*dx) * (flux_burgers(hoyre_nabo) - flux_burgers(venstre_nabo)))

# Partall gir like mange punkter på hver side av spranget ved x = 0.
T = 1.6
nt = 201
xmin, xmax = -4.0, 4.0
nx = 800
t_grid = np.linspace(0.0, T, nt)
x_grid = np.linspace(xmin, xmax, nx)
dt = T / (nt - 1)
dx = (xmax - xmin) / (nx - 1)

# Vis et utsnitt slik at vi ser punktene på hver side av x = 0.
plt.plot(x_grid, np.zeros_like(x_grid), "o")
plt.axvline(0, color="black", linestyle="--")
plt.xlim(-6*dx, 6*dx)
plt.title("Beregningspunkter nær x = 0")
plt.xlabel("x")
plt.yticks([])
plt.show()
```

**Fordypning.** Hvordan kan vi ellers finne fluksen mellom to naboceller med ulike verdier? Godunovs metode løser et lokalt problem med én konstant verdi på hver side av et sprang. Et slikt problem kalles et *Riemann-problem*. Vi ser eksempler på slike startprofiler i [4.4](#shock-speed) og [4.5](#rarefaction).
