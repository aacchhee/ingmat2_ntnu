### Hvordan blir et rutenett til en matrise?

En kvadratisk plate har side 3 cm. Vi bruker $h=1$ cm. Øvre kant holder 80 °C, de andre 20 °C. Vi nummererer de fire indre punktene fra venstre mot høyre, én rad om gangen. Strekene markerer hjørner. Ingen indre punkter har et hjørne som direkte nabo.

| 0 cm | 1 cm | 2 cm | 3 cm |
|:---:|:---:|:---:|:---:|
| – | 80 | 80 | – |
| 20 | $u_0$ | $u_1$ | 20 |
| 20 | $u_2$ | $u_3$ | 20 |
| – | 20 | 20 | – |

Ved $u_0$ er to naboer kjente, og to er ukjente. Uten varmekilder får vi $4u_0=80+20+u_1+u_2$. Første rad i matrisen blir `[4, -1, -1, 0]`. Hvorfor står det null foran $u_3$?

I hvert punkt gjør vi det samme. Skriv 4 på punktets egen plass i raden, $-1$ for hver ukjent nabo og 0 ellers. Summer de kjente naboverdiene på høyre side. Hvis vi har en varmekilde, legger vi til $q_i h^2$ der også. I koden står høyresidene i listen `side`.

Denne gangen viser `imshow` bare de fire indre punktene. Rad 0 i kartet viser derfor $u_0$ og $u_1$, like under den varme kanten. Vi beholder samme fargeskala som før.

```{.pyodide-python}
#| label: pde-plate-temperature-map
import numpy as np
import matplotlib.pyplot as plt

A = np.array([[ 4, -1, -1,  0],
              [-1,  4,  0, -1],
              [-1,  0,  4, -1],
              [ 0, -1, -1,  4]])
side = [100, 100, 40, 40]
u = np.linalg.solve(A, side)
kart = u.reshape(2, 2)
print("Indre temperaturer:")
print(kart)
print("Til overs i hver ligning:", A @ u - side)

fig, ax = plt.subplots()
bilde = ax.imshow(kart, vmin=20, vmax=80, cmap="inferno")
fig.colorbar(bilde, ax=ax, label="Temperatur (°C)")
ax.set(xticks=[0, 1], yticks=[0, 1], xlabel="Kolonne", ylabel="Rad")
plt.show()
```

`reshape(2, 2)` legger de fire tallene tilbake i to rader. Vi får 42,5 °C i øverste rad og 27,5 °C i nederste. Hvilken av de to radene er nærmest den varme kanten?

### To ulike kontroller

- **Har vi løst ligningene?** `A @ u` beregner venstresidene. Differansen `A @ u - side` kalles **residualen**. Den skal være null bortsett fra små avrundingsfeil.
- **Har vi satt opp riktige ligninger?** Bytt ut én av de to verdiene 100 med 40. Se på residualen og på symmetrien i kartet. Hvilken kontroll oppdager at du har glemt et bidrag fra den varme kanten?

Selv en riktig løsning av ligningssystemet er en tilnærming til temperaturen i en virkelig plate. For å undersøke feilen fra selve gitteret kan vi sammenligne løsninger på flere gitter ved de samme fysiske punktene.

::: {.reading-step title="Gå i dybden · Finere gitter på platen"}
Med $n$ intervaller langs hver kant er $h=3/n$ cm, og det er $m=n-1$ indre punkter i hver retning. Vi nummererer dem som før, én rad om gangen. Punktet i rad `i` og kolonne `j` får nummer `p = i*m + j`. For hver av de fire naboene setter vi enten inn $-1$ i matrisen eller legger kantverdien til høyre side.

```{.pyodide-python}
#| label: pde-plate-finer-grid
import numpy as np

def platekart(n):
    m = n - 1                          # indre punkter i hver retning
    A = np.zeros((m*m, m*m))
    side = np.zeros(m*m)
    for i in range(m):                 # rad, ovenfra
        for j in range(m):             # kolonne, fra venstre
            p = i*m + j
            A[p, p] = 4
            # Naboene V, H, O og U som (rad, kolonne)
            for r, k in [(i, j-1), (i, j+1), (i-1, j), (i+1, j)]:
                if r == -1:
                    side[p] += 80        # nabo på den varme kanten
                elif r == m or k == -1 or k == m:
                    side[p] += 20        # nabo på en annen kant
                else:
                    A[p, r*m + k] = -1   # indre nabo
    u = np.linalg.solve(A, side)
    return u.reshape(m, m)

eksakt = 42.8431
for n in [3, 6, 12, 24]:
    # Punktet 1 cm fra venstre kant og 1 cm under den varme kanten
    verdi = platekart(n)[n//3 - 1, n//3 - 1]
    print("h =", 3/n, "cm:", round(verdi, 3), "°C. Feil:", round(eksakt - verdi, 3))
```

Vi følger punktet $u_0$ fra kartet over. Med $n=3$ får vi 42,5 °C som før. `eksakt` er den nøyaktige løsningen av Laplaces ligning i punktet, med fire desimaler. Den kan regnes ut som en uendelig sum av sinusledd. Feilene blir 0,343, 0,116, 0,032 og 0,008 grader. Hver halvering av $h$ deler feilen på et tall som nærmer seg fire. Det passer med [andre ordens nøyaktighet](pde-02-grid.qmd#second-derivative).
:::

::: {.reading-step title="Gå i dybden · Kan vi fylle et hull i et bilde?"}
Én piksel mangler i et gråtonebilde. Naboene til venstre og over har gråtone 40. Til høyre og under er verdien 200. Hvilken gråtone ville du valgt i hullet?

Vi prøver å erstatte den manglende pikselen med gjennomsnittet av de fire naboene, slik vi gjorde for punktet midt i platen. Da får vi $(40+40+200+200)/4=120$. Vi setter inn 120 og sjekker ligningen. Residualen blir $4\cdot120-480=0$.

Så finner vi originalbildet. Hullet lå akkurat på den mørke siden av en skarp kant. Der sto det 40. **Vi bommet med 80** selv om vi løste ligningen helt riktig. Når vi tar gjennomsnittet, får vi en gråtone som kanskje aldri var der.
:::
