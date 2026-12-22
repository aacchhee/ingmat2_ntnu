### Samme skål fra to vinkler

Vi kan skrive skålene fra fane 2.1 og 2.3 som

$$
f(x,y)=(x-2)^2+b(y+1)^2+5.
$$

I fane 2.1 er $b=1$. I fane 2.3 er $b=4$, og skålen er smalere. Vi starter i $(5,0)$. Blir veien ned kortest hvis vi hele tiden velger den retningen som er brattest akkurat der vi står?

### Hvorfor går vi i sikksakk?

Bruk $b=4$ og $\alpha=0{,}225$. Fra startpunktet $(5,0)$ er gradienten $(6,8)^T$. Vi får

$$
\begin{aligned}
x_1 &= 5-0{,}225\cdot6=3{,}65,\\
y_1 &= 0-0{,}225\cdot8=-1{,}8.
\end{aligned}
$$

Vi er forbi $y=-1$. Nå har den andre komponenten skiftet fortegn, $8(-1{,}8+1)=-6{,}4$. Dermed blir $y_2=-1{,}8+0{,}225\cdot6{,}4=-0{,}36$. Vi krysser linjen én gang til. Finn de to stegene i kartet under skålen. De blå prikkene viser hvor vi lander etter hvert steg med gradientmetoden. Den oransje streken viser ett Newton-steg. Under skålen ser du samme vei ovenfra. Hver grå kurve binder sammen punkter med lik høyde.

![](/_includes/optimisation/g/02-descent/bowl.webp){width=590 fig-alt="Gradientmetoden går i sikksakk fra (5, 0) mot bunnen i (2, −1). Newtons metode treffer bunnen i ett steg."}

Følg den blå streken fra start. Hvor mange ganger krysser den linjen $y=-1$? Kjør først illustrasjonen som den står. Prøv deretter bare `b = 1`. Tror du vi fortsatt vil krysse linjen?

**Slik leser du tegnekoden.** Løkken tar de samme stegene som i fane 2.1. `xs.append(x)` og `ys.append(y)` legger de nye koordinatene bakerst i hver sin liste. Følg dem ned til `kart.plot`, som tegner punktene med linjestykker mellom. Koden for å vise den samme banen i tre dimensjoner er ferdig og kan stå uendret.

```{.pyodide-python}
#| label: optimisation-descent-bowl-path
import numpy as np
import matplotlib.pyplot as plt

# Prøv å endre ett av disse tallene om gangen.
b = 4
alfa = 0.225
x, y = 5, 0
antall_steg = 8

def f(x, y):
    return (x-2)**2 + b*(y+1)**2 + 5

# Ett Newton-steg fra starten
nx = x - 2*(x-2)/2
ny = y - 2*b*(y+1)/(2*b)

# Ta vare på punktene i gradientmetoden.
xs, ys = [x], [y]
for i in range(antall_steg):
    gx, gy = 2*(x-2), 2*b*(y+1)
    x = x - alfa*gx
    y = y - alfa*gy
    xs.append(x)
    ys.append(y)

# Velg et rutenett som rommer hele banen.
vidde = max(3.4, max(abs(np.array(xs)-2)) + 0.4)
dybde = max(1.7, max(abs(np.array(ys)+1)) + 0.4)
X, Y = np.meshgrid(np.linspace(2-vidde, 2+vidde, 90),
                   np.linspace(-1-dybde, -1+dybde, 90))
Z = f(X, Y)

# Øverst tegner vi skålen i tre dimensjoner.
fig = plt.figure(figsize=(6, 8))
flate = fig.add_subplot(2, 1, 1, projection="3d", computed_zorder=False)
kart = fig.add_subplot(2, 1, 2)
flate.plot_surface(X, Y, Z, cmap="YlGnBu", alpha=0.52, zorder=1)
flate.view_init(elev=50, azim=-132)
flate.set_box_aspect((vidde, dybde, dybde), zoom=1.1)
flate.scatter(2, -1, 5, marker="*", color="black", s=120, zorder=5)
flate.set(xlabel="x", ylabel="y", zlabel="Høyde")

# Nederst ser vi de samme høydene som nivåkurver.
kart.axhline(-1, color="0.4", ls="--", lw=1)
kart.contour(X, Y, Z, levels=[5.2, 6, 7, 9, 13, 18, 23],
             colors="0.65", linewidths=0.9)

# Legg banene på flaten og i kartet.
for xx, yy, farge, navn in [([xs[0], nx], [ys[0], ny], "#bf5000", "Newton"),
                             (xs, ys, "#1355ad", "Gradient")]:
    # Følg flaten også mellom de beregnede punktene.
    mellom = np.linspace(0, len(xx)-1, 201)
    u = np.interp(mellom, range(len(xx)), xx)
    v = np.interp(mellom, range(len(yy)), yy)
    flate.plot(u, v, f(u, v), color=farge, lw=2.5, zorder=3)
    flate.scatter(xx, yy, f(np.array(xx), np.array(yy)),
                  color=farge, depthshade=False, zorder=4)
    kart.plot(xx, yy, "o-", color=farge, label=navn, lw=2, ms=5)

# Marker bunnen og starten i kartet.
kart.plot(2, -1, "*", color="black", ms=13, label="Bunn")
kart.annotate("Start", (xs[0], ys[0]), xytext=(-14, 10), textcoords="offset points")
kart.set(xlabel="x", ylabel="y", aspect="equal")
kart.legend(loc="upper center", bbox_to_anchor=(0.5, -0.23), ncol=3)
fig.subplots_adjust(top=0.98, bottom=0.13, hspace=0.04)
plt.show()
```

### Hva gjør skålen smal?

Med $b=4$ er det brattere på tvers av dalen enn på langs. Se på første steg fra $(5,0)$. Gradienten er $(6,8)^T$, så med $\alpha=0{,}225$ får vi $x=3{,}65$ og $y=-1{,}8$. Vi har krysset den stiplede linjen $y=-1$ allerede i første steg.

Se på avviket $y+1$. Det starter på $1$, blir $-0{,}8$ og så $0{,}64$. Hvert steg ganger avviket med $1-8\alpha=-0{,}8$. Vi krysser altså linjen i alle åtte steg og kommer likevel nærmere bunnen hver gang.

Prøv én endring om gangen og sammenlign med figuren over kodevinduet.

| Endring | Hva skal du se etter? |
|:---|:---|
| Sett `b = 1`. | Nivåkurvene blir sirkler. Hvorfor følger de to metodene samme vei nå? |
| Sett `b = 4` og `alfa = 0.125`. | Hvor mange steg trenger vi for å treffe linjen $y=-1$? |
| Behold `b = 4` og sett `alfa = 0.25`. | Blir avstanden til linjen $y=-1$ mindre? |

Når $b=1$, peker den negative gradienten rett mot bunnen. Den blå og den oransje streken ligger da oppå hverandre. For $b=4$ og $\alpha=0{,}125$ forsvinner hele feilen i $y$ på ett steg. Med $\alpha=0{,}25$ skifter feilen fortegn uten å avta.

Newton bruker krumningen i hver retning og treffer bunnen i ett steg i alle tre forsøkene. Det skyldes at funksjonen her er en kvadratisk skål.
