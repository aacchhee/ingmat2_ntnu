### Forbi bunnen

Tenk deg et snitt gjennom en dal med høyde $f(x)=(x-2)^2+5$. Du står ved $x=3$. Her er $f(3)=6$ og stigningstallet $f'(3)=2$. Går du én enhet mot venstre, treffer du bunnen. Går du to, er du like høyt som du startet.

I **gradientmetoden** går vi mot venstre når den deriverte er positiv, og mot høyre når den er negativ. Den positive **skrittfaktoren** $\alpha$ svarer til $h$ i [fellesmodulen](felles-02-partials.qmd#along-gradient). Vi bruker minustegn for å gå nedover. Den nye posisjonen er

$$
x_{\text{ny}}=x-\alpha f'(x).
$$

Steget har lengde $\alpha|f'(x)|$. Prøv først $\alpha=1$. Da får vi $x_{\text{ny}}=3-1\cdot 2=1$. Vi flytter oss altså to enheter selv om skrittfaktoren er 1. På figuren ser du at starten og slutten av steget ligger like høyt på hver sin side av bunnen.

![](/_includes/optimisation/g/02-descent/snitt.webp){width=395 fig-alt="På parabelen ligger startpunktet (3, 6) og det nye punktet (1, 6) like høyt. Bunnen ligger i (2, 5)."}

Hva skjer hvis vi bruker $\alpha=0{,}5$ eller $\alpha=1{,}25$? Skriv `alfa = 0.5` og deretter `alfa = 1.25` i Python.

```{.pyodide-python}
#| label: optimisation-descent-first-step
alfa = 1
x = 3
ny = x - alfa*(2*x-4)
print("Nytt punkt:", ny)
print("Høyde:", (ny-2)**2 + 5)
```

Sett `alfa` til samme verdi i vinduet under. `ax.plot` tegner parabelen, og de to linjene med `ax.scatter` markerer startpunktet og det nye punktet.

```{.pyodide-python}
#| label: optimisation-descent-step-on-parabola
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return (x-2)**2 + 5

x = 3
alfa = 1
ny = x - alfa * (2*x - 4)
print("Nytt punkt", ny, "  Høyde", f(ny))

t = np.linspace(0, 4, 101)
fig, ax = plt.subplots()
ax.plot(t, f(t))
ax.scatter(x, f(x), label="Start", zorder=3)
ax.scatter(ny, f(ny), label="Etter ett steg", zorder=3)
ax.set(xlabel="Posisjon x", ylabel="Høyde f(x)")
ax.legend()
plt.show()
```

Med $\alpha=0{,}5$ kommer vi til $x=2$. Med $\alpha=1{,}25$ havner vi ved $x=0{,}5$, der høyden er $7{,}25$. Selv når vi starter i riktig retning, kan et langt steg bringe oss høyere opp.

### To koordinater

Vi skal nå minimere en funksjon uten bibetingelser. På kartet kan vi bevege oss både østover og nordover. Høyden er

$$
f(x,y)=(x-2)^2+(y+1)^2+5.
$$

Vi ser av kvadratene at bunnen er i $(2,-1)$, med høyde $5$. La oss bruke det til å kontrollere metoden. Fra fellesmodulen kjenner vi **gradienten**, paret av partiellderiverte,

$$
\nabla f(x,y)=\begin{pmatrix}2x-4\\2y+2\end{pmatrix}.
$$

Gradienten peker brattest oppover når den er ulik null. Den motsatte retningen peker brattest nedover. Vi trekker derfor $\alpha$ ganger gradienten fra punktet der vi står. Steget har lengde $\alpha\|\nabla f\|$. I $(3,2)$ er gradienten $(2,6)^T$. Med $\alpha=1/4$ får vi

$$
\begin{aligned}
x_{\text{ny}}&=3-\tfrac14\cdot2=2{,}5,\\
y_{\text{ny}}&=2-\tfrac14\cdot6=0{,}5.
\end{aligned}
$$

Regn ut neste punkt for hånd. I løkken gir `range(4)` tallene 0, 1, 2 og 3. Derfor skriver vi `k+1` for å nummerere stegene fra 1 til 4. Kjør alle fire stegene og sammenlign med svaret ditt. Prøv også `alfa = 1`.

```{.pyodide-python}
#| label: optimisation-descent-four-steps
x, y = 3, 2
alfa = 0.25
for k in range(4):
    gx = 2*x - 4
    gy = 2*y + 2
    x = x - alfa*gx
    y = y - alfa*gy
    print("Steg", k+1, "  Punkt", x, y)
```

Vi regner ut **begge** de deriverte i det gamle punktet før vi flytter på noen av koordinatene. Å gjenta en slik oppdatering kalles å **iterere**.

Med $\alpha=1/4$ får vi $x=2{,}25$ og $y=-0{,}25$ etter to steg. Avstanden til bunnen halveres for hvert steg. Med $\alpha=1$ veksler vi mellom $(3,2)$ og $(1,-4)$. Høyden er 15 i begge punktene.
