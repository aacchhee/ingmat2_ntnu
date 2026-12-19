### Hvordan blir et rutenett til en matrise?

En kvadratisk plate har side 3 cm. Vi bruker $h=1$ cm. Øvre kant holder 80 °C, de andre 20 °C. Vi nummererer de fire indre punktene fra venstre mot høyre, én rad om gangen. Strekene markerer hjørner. Ingen indre punkter har et hjørne som direkte nabo.

| 0 cm | 1 cm | 2 cm | 3 cm |
|:---:|:---:|:---:|:---:|
| – | 80 | 80 | – |
| 20 | $u_0$ | $u_1$ | 20 |
| 20 | $u_2$ | $u_3$ | 20 |
| – | 20 | 20 | – |

Ved $u_0$ er to naboer kjente, og to er ukjente. Uten varmekilder får vi $4u_0=80+20+u_1+u_2$. Første rad i matrisen blir `[4, -1, -1, 0]`. Hvorfor står det null foran $u_3$?

I hvert punkt gjør vi det samme. Skriv 4 på punktets egen plass i raden, $-1$ for hver ukjent nabo og 0 ellers. Summer de kjente naboverdiene på høyre side. Hvis vi har en varmekilde, legger vi til $q_i h^2$ der også.

Denne gangen viser `imshow` bare de fire indre punktene. Rad 0 i kartet viser derfor $u_0$ og $u_1$, like under den varme kanten. Vi beholder samme fargeskala som før.

```{pyodide-python}
#| label: plate-g-kart
import numpy as np
import matplotlib.pyplot as plt

A = np.array([[ 4, -1, -1,  0],
              [-1,  4,  0, -1],
              [-1,  0,  4, -1],
              [ 0, -1, -1,  4]])
b = [100, 100, 40, 40]
u = np.linalg.solve(A, b)
kart = u.reshape(2, 2)
print("Indre temperaturer:")
print(kart)
print("Til overs i hver ligning:", A @ u - b)

fig, ax = plt.subplots()
bilde = ax.imshow(kart, vmin=20, vmax=80, cmap="inferno")
fig.colorbar(bilde, ax=ax, label="Temperatur (°C)")
ax.set(xticks=[0, 1], yticks=[0, 1], xlabel="Kolonne", ylabel="Rad")
plt.show()
```

`reshape(2, 2)` legger de fire tallene tilbake i to rader. Vi får 42,5 °C i øverste rad og 27,5 °C i nederste. Hvilken av de to radene er nærmest den varme kanten?

### To ulike kontroller

- **Har vi løst ligningene?** `A @ u` beregner venstresidene. Differansen `A @ u - b` kalles **residualen**. Den skal være null bortsett fra små avrundingsfeil.
- **Har vi satt opp riktige ligninger?** Bytt ut én av de to verdiene 100 med 40. Se på residualen og på symmetrien i kartet. Hvilken kontroll oppdager at du har glemt et bidrag fra den varme kanten?

Selv en riktig løsning av ligningssystemet er en tilnærming til temperaturen i en virkelig plate. For å undersøke feilen fra selve gitteret kan vi sammenligne løsninger på flere gitter ved de samme fysiske punktene.
