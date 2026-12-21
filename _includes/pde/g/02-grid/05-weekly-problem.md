### En stav med ujevn oppvarming

En 1 cm lang stav holdes på 20 °C i begge ender. Oppvarmingen øker mot høyre. Modellen er

$$
-u''(x)=12x^2,\;0<x<1.
$$

1. Kontroller ved derivasjon og innsetting at $u(x)=20+x-x^4$ er en løsning. Finn stedet med høyest temperatur ved å regne på $u'(x)$. Hvorfor er det ikke akkurat ved den kraftigste oppvarmingen?
2. Bruk først to like lange intervaller. Skriv ligningen for det ene indre punktet og regn ut temperaturen der for hånd.
3. Koden nedenfor løser foreløpig problemet **uten** kilde. Legg til kildebidraget $h^2q(x_i)$ på riktig plass for hvert indre punkt. Undersøk først om du får samme svar som for hånd.
4. Prøv 4, 8 og 16 intervaller. Lag en tabell med $h$, temperaturen i midten og absolutt feil der. Hvor mye mindre blir feilen fra rad til rad? Sammenlign med det du fant for den andrederiverte.

`n` teller intervallene. Tenk deg først `n = 4`. Da har vi fem punkter og tre ukjente fordi temperaturene i begge ender er kjent. Generelt har vi $n-1$ ukjente.

- `np.zeros((3, 3))` lager en matrise med tre rader og tre kolonner fylt med nuller. `np.zeros(3)` lager en vektor med tre nuller til høyresiden `b`.
- `range(3)` gir 0, 1 og 2. På rad `j` regner vi med $x=(j+1)h$. `A[1, 0]` er tallet i andre rad og første kolonne. De to `if`-setningene tar bare med ukjente naboer.
- `b[0]` er første plass og `b[-1]` er siste. Med fire intervaller ligger midten i `u[1]` siden venstre endepunkt er utelatt. For et partall `n` gir heltallsdivisjonen `n//2` nummeret til midtpunktet på hele gitteret, regnet fra 0. I listen over ukjente bruker vi derfor `u[n//2-1]`.

```{.pyodide-python}
#| label: pde-grid-mesh-refinement
#| task: "Løs −u″(x) = 12x² på [0,1] med 20 °C i begge ender. Legg kilden inn i høyresiden. Sammenlign midtverdien for 2, 4, 8 og 16 intervaller med u=20+x-x⁴."
#| feedback-policy: pde-investigation
import numpy as np

n = 2
h = 1/n
A = np.zeros((n-1, n-1))
b = np.zeros(n-1)
for j in range(n-1):
    x = (j+1)*h
    A[j, j] = 2
    if j > 0:
        A[j, j-1] = -1
    if j < n-2:
        A[j, j+1] = -1
    b[j] = 0  # Bytt ut med bidraget fra varmekilden

b[0] += 20
b[-1] += 20
u = np.linalg.solve(A, b)
print("Indre temperaturer:", u)
print("I midten:", u[n//2-1])
```

Med bare én ukjent havner begge randbidragene i samme ligning. Tegnet `+=` legger til det som står på høyre side. Hva ville skjedd om vi brukte `=` på de to siste linjene som endrer `b`?
