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

Sett temperaturene tilbake i den første ligningen. Hvor nær null kommer du når du regner ut $4u_0-u_1-u_2-100$? I Python gjør `A @ u - side` det samme for alle fire ligningene. Vi kaller forskjellene **residualen**. Små tall her forteller at temperaturene passer godt i ligningene. Men passer ligningene til det vi vil beskrive?

### Fra randverdier til et bilde {#image-reconstruction}

En piksel er en liten rute i et bilde. Hvis én rute mangler, kan vi prøve å fylle den med gjennomsnittet av de fire naboene. Tenk på en skarp kant mellom svart og hvitt. Hva skjer med kanten hvis vi setter inn grått?

::: {.reading-step title="Gå i dybden · Kan vi stole på én reparert piksel?"}
Én piksel mangler i et gråtonebilde. Naboene til venstre og over har gråtone 40. Til høyre og under er verdien 200. Hvilken gråtone ville du valgt i hullet?

Vi prøver å erstatte den manglende pikselen med gjennomsnittet av de fire naboene. Da får vi $(40+40+200+200)/4=120$. Vi setter inn 120 og sjekker ligningen. Residualen blir $4\cdot120-480=0$.

Så finner vi originalbildet. Hullet lå akkurat på den mørke siden av en skarp kant. Der sto det 40. **Vi bommet med 80** selv om vi løste ligningen helt riktig. Når vi tar gjennomsnittet, får vi en gråtone som kanskje aldri var der.
:::

Nå mangler ni piksler i et bilde av en overflate. Vi har tatt vare på originalen så vi kan sjekke etterpå hvor godt vi traff. Hver piksel har en gråtone fra 0 (svart) til 255 (hvitt). I denne matrisen har vi beholdt de 16 verdiene på randen. Hvor vil du tegne skillet mellom mørkt og lyst?

$$
\begin{pmatrix}
40&40&200&200&200\\
40&?&?&?&200\\
40&?&?&?&200\\
40&?&?&?&200\\
40&40&200&200&200
\end{pmatrix}
$$

Vi prøver [Laplaces ligning](#laplace) $u_{xx}+u_{yy}=0$ som modell for en jevn overgang. Pikslene er kvadratiske. Hvert ukjent tall skal være gjennomsnittet av naboene over, under, til venstre og til høyre.

#### Én runde med Jacobi

Se på ruten i midten. Alle fire naboene mangler også. Vi trenger en måte å komme i gang på og en måte å forbedre anslaget på.

Vi starter med null i de ni rutene. I **Jacobi-iterasjon** leser vi alle naboene fra den gamle matrisen og skriver svarene i en ny. Slik blir første anslag øverst til venstre i det indre $(40+0+40+0)/4=20$. Hva blir første anslag helt i midten?

::: {.reading-step title="Gå i dybden · Skal vi bruke den nye naboen med én gang?"}
To nabopiksler har gråtonene 12 og 28. De tre andre naboene til den første har sum 52, og de tre andre til den andre har sum 84.

1. Første nye verdi er $(52+28)/4=20$.
2. Andre nye verdi er $(84+12)/4=24$. Begge regnestykkene leser fra samme bilde.
3. Skriver vi over 12 med 20 med én gang, får vi $(84+20)/4=26$. Da avhenger resultatet av hvilken piksel vi tar først.

Øk den gamle verdien 28 til 32. Første svar blir $84/4=21$. Andre svar er fortsatt 24 i denne Jacobi-runden.
:::

Midten får fortsatt 0 i første runde. Først i neste runde kan tallene fra kanten nå helt inn. Vi gjentar til den største endringen er under $10^{-6}$ gråtonetrinn, med høyst 100 runder. Kjør vinduene i rekkefølge. Prøv først `grense = 1` for å se hvilke ruter som får informasjon fra kanten med én gang.

```{.pyodide-python}
#| label: pde-plate-image-iteration
#| task: "Fyll ni hull i et bilde med Jacobi-iterasjon. Følg midten og randen etter én runde og ved konvergens. Sammenlign en kant, en jevn overgang og en lys flekk."
#| feedback-policy: measurement-study
import numpy as np

motiv = "kant"
grense = 100
rad = [40, 40, 200, 200, 200]
if motiv == "jevn":
    rad = [40, 80, 120, 160, 200]
original = np.array([rad]*5, dtype=float)
if motiv == "flekk":
    original[2, 2] = 250

u = original.copy()
u[1:-1, 1:-1] = 0
for runde in range(1, grense+1):
    ny = u.copy()  # Randen blir stående
    for i in range(1, 4):
        for j in range(1, 4):
            ny[i, j] = (u[i-1, j] + u[i+1, j]
                        + u[i, j-1] + u[i, j+1])/4
    endring = np.max(abs(ny-u))
    u = ny
    if endring < 1e-6:
        break
else:
    print("Nådde grensen før endringen ble liten nok.")
print("Runder:", runde, "Største endring:", endring)
print(u.round(1))
```

`else` står på linje med `for runde`. Meldingen kommer bare hvis løkken bruker alle rundene uten å stoppe med `break`.

#### To måter å kontrollere bildet på

Sett `grense = 100` og kjør på nytt. Nummerer de ni ukjente rad for rad som i temperaturkartet. For `"kant"` og `"flekk"` blir første ligning $4u_0-u_1-u_3=40+40$. For `"jevn"` blir høyresiden $40+80$.

Stoppgrensen gjelder endringen mellom to runder. Sjekk også residualen $A\mathbf u-\mathbf b$. Hvis Jacobi og `np.linalg.solve` gir nesten samme bilde, må det da ligne originalen?

**Følg én rute før du kjører.** I bildet teller vi med randen. I vektoren teller vi bare de indre rutene fra null. Midten `(i, j) = (2, 2)` får nummer $p=3(2-1)+(2-1)=4$. Over og under ligger 1 og 7. Til venstre og høyre ligger 3 og 5. Rad 4 i `A` får derfor 4 på diagonalen og $-1$ i disse fire kolonnene. For en nabo på randen kjenner vi verdien og legger den i `b` i stedet.

```{.pyodide-python}
#| label: pde-plate-image-check
#| task: "Kontroller residualen og forskjellen fra direkte løsning for de ni indre pikslene. Sammenlign med feilen mot originalen. Forklar hva randen kan fortelle om en skjult lys flekk."
#| feedback-policy: measurement-study
import matplotlib.pyplot as plt

A = 4*np.eye(9)
b = np.zeros(9)
for i in range(1, 4):
    for j in range(1, 4):
        p = 3*(i-1) + j-1
        for r, k in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
            if r in [0, 4] or k in [0, 4]:
                b[p] += u[r, k]
            else:
                A[p, 3*(r-1) + k-1] = -1

indre = u[1:-1, 1:-1].reshape(9)
direkte = np.linalg.solve(A, b)
print("Største absolutte residual:", f"{max(abs(A @ indre-b)):.2e}")
print("Avstand til direkte løsning:", f"{max(abs(indre-direkte)):.2e}")
print("Største bildefeil:", round(np.max(abs(u-original)), 6))

fig, akser = plt.subplots(1, 2, figsize=(3.2, 2.2), dpi=80)
for ax, data, navn in zip(akser, [u, original], ["Beregnet", "Original"]):
    ax.imshow(data, cmap="gray", vmin=0, vmax=255, interpolation="nearest")
    ax.set(title=navn, xlabel="Kolonne", xticks=[0, 2, 4], yticks=[0, 2, 4])
akser[0].set_ylabel("Rad")
fig.tight_layout(pad=0.5)
plt.show()
```

**Prøv selv.** Kjør begge vinduene med `motiv = "kant"` og deretter med `motiv = "flekk"`. Bruk `grense = 100` i begge forsøkene. Sammenlign residual og største bildefeil. Prøv også `"jevn"`. Skarp kant og lys flekk har samme rand. Kan løsningen få verdien 250 i midten? Bruk maksimumsprinsippet.

Se først på avstanden mellom de to beregningene. Se så på forskjellen mellom det utfylte bildet og originalen. Hvilken av de to forskjellene kan vi gjøre mindre ved å kjøre flere runder?

- **Iterasjonsfeil** måler vi mot direkte løsning på samme gitter.
- **Diskretiseringsfeil** fra naboregelen kan vi undersøke med finere gitter for samme kontinuerlige problem.
- **Modellfeil** kan stå igjen selv med liten residual. En lys ripe kan bryte med antakelsen om en jevn overgang. Ville du godkjent overflaten ut fra det utfylte bildet?

::: {.reading-step title="Gå i dybden · Finere gitter på platen"}

#### Valgfri kontroll med finere gitter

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

Følg punktet 1 cm fra venstre og 1 cm fra toppen. Hvor mye mindre blir feilen når du halverer $h$? Referansen `eksakt` er avrundet til fire desimaler.

:::
