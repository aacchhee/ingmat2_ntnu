### Kan vi bomme på midten?

Da vi tegnet en flate i fellesmodulen, regnet vi bare ut høyden i punktene på et rutenett. Hva om det laveste punktet ligger mellom dem?

Vi leter etter bunnen av skålen $f(x,y)=x^2+y^2$ i kvadratet $[-1,1]\times[-1,1]$. Vi kjenner svaret på forhånd. Bare i $(0,0)$ blir begge kvadratene null. Det gjør skålen nyttig når vi skal teste en søkemetode.

I et **gittersøk** velger vi noen faste verdier for hver koordinat og prøver alle kombinasjonene. Med fire jevnt fordelte verdier fra $-1$ til $1$ får vi

$$
-1,\quad -\tfrac13,\quad \tfrac13,\quad 1.
$$

Hold $x=-1/3$ fast og prøv de fire verdiene av $y$ på papir. Ved $y=-1$ får vi $1/9+1=10/9$. Ved $y=-1/3$ får vi $1/9+1/9=2/9$. De to siste verdiene av $y$ gir de samme tallene i motsatt rekkefølge. Hvilken annen rad får de samme fire svarene?

Nå legger vi én løkke inni en annen. Den ytre velger først $x=-1$. Den indre prøver alle fire $y$-verdiene før $x$ går videre til $-1/3$. Vi starter med `best = 2` fra hjørnet $(-1,-1)$. For hvert nytt punkt beholder `min` det minste av det gamle og det nye tallet. Prøv `n = 4` og så `n = 5`.

```{.pyodide-python}
#| label: optimisation-search-grid-loops
import numpy as np

n = 4
akse = np.linspace(-1, 1, n)
best = 2
for x in akse:
    for y in akse:
        best = min(best, x**2 + y**2)
print("Minste verdi:", best)
```

`meshgrid` gir oss de samme kombinasjonene av $x$ og $y$ som løkkene. `np.min` velger den minste av alle høydene på gitteret. Vi tegner et punkt for hver kombinasjon og et rødt kryss i bunnen. Hvilke av punktene er nærmest krysset? Prøv så `n = 5`.

```{.pyodide-python}
#| label: optimisation-search-meshgrid-search
import numpy as np
import matplotlib.pyplot as plt

n = 4
akse = np.linspace(-1, 1, n)
X, Y = np.meshgrid(akse, akse)
best = np.min(X**2 + Y**2)
print("Minste verdi på gitteret", best)

plt.plot(X, Y, "bo")
plt.plot(0, 0, "rx", markersize=12)
plt.axis("equal")
plt.xlabel("x")
plt.ylabel("y")
plt.show()
```

`np.linspace` tar med begge endepunktene. Med fire verdier på hver akse ligger de fire nærmeste punktene i $(\pm 1/3,\pm 1/3)$. Alle gir $2/9$. Med fem verdier kommer null med på begge aksene. Da treffer vi bunnen.

På dette symmetriske intervallet vil et partall punkter per akse alltid gi en liten åpning rundt null. Også 100 punkter per akse bommer på origo. Dobler vi antallet per akse, må vi regne ut fire ganger så mange funksjonsverdier.

### Samme antall forsøk

Hva om vi bruker de 16 forsøkene på tilfeldige punkt i det samme kvadratet? Nå kan et punkt havne tett ved bunnen, mens andre deler av kvadratet kan stå tomme.

`range(16)` gir heltallene 0 til 15. Det gir 16 runder i løkken. I hver runde trekker vi to koordinater. `uniform(-1, 1)` trekker et tall jevnt fordelt mellom $-1$ og $1$. Tallet i `seed` gjør at vi kan gjenta forsøket. Bytt 7 med 8 og sammenlign med gittersøket.

```{.pyodide-python}
#| label: optimisation-search-random-minimum
import random

random.seed(7)
best = 2
for i in range(16):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)
    best = min(best, x**2 + y**2)
print("Minste verdi:", best)
```

Vi kan tegne hvert punkt med `plt.plot` med en gang vi har trukket det. Bruk samme tall i `seed` i de to kodevinduene hvis du vil sammenligne.

```{.pyodide-python}
#| label: optimisation-search-random-points-plot
import random
import matplotlib.pyplot as plt

random.seed(7)
best = 2
for i in range(16):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)
    best = min(best, x**2 + y**2)
    plt.plot(x, y, "bo")

print("Minste verdi blant de 16 punktene", best)
plt.plot(0, 0, "rx", markersize=12)
plt.axis("scaled")
plt.xlim(-1, 1)
plt.ylim(-1, 1)
plt.xlabel("x")
plt.ylabel("y")
plt.show()
```

Med 7 får vi omtrent $0{,}0665$. Det er lavere enn $2/9$, men vi vet at det finnes en enda lavere verdi. Både gitteret og det tilfeldige søket forteller oss hva som er best **blant punktene vi har prøvd**. En garanti for hele området krever et eget argument.
