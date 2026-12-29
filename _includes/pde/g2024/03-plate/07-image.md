### Kan en ripe forsvinne fra et kontrollbilde?

Ni piksler mangler i et bilde av en overflate. Hver piksel har en gråtone fra 0 (svart) til 255 (hvitt). I denne matrisen har vi beholdt de 16 verdiene på randen. Hvor vil du tegne skillet mellom mørkt og lyst?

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

### Fyll inn én gang om gangen

Vi starter med null i de ni rutene. I **Jacobi-iterasjon** leser vi alle naboene fra den gamle matrisen og skriver svarene i en ny. Slik blir første anslag øverst til venstre i det indre $(40+0+40+0)/4=20$. Hva blir første anslag helt i midten?

Vi gjentar til den største endringen er under $10^{-6}$ gråtonetrinn, med høyst 100 runder. Kjør vinduene i rekkefølge. Prøv først `grense = 1` for å se hvilke ruter som får informasjon fra kanten med én gang.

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

### To måter å kontrollere bildet på

Sett `grense` tilbake til 100 og kjør på nytt. Nummerer de indre rutene fra 0 til 8, rad for rad. Flytter vi de ukjente naboene til venstre, gir første rute $4u_0-u_1-u_3=80$. Det er samme system $A\mathbf u=\mathbf b$ som i [temperaturkartet](#heatmap), nå med ni ukjente.

Hvor stor forskjell venter du mellom Jacobi og `np.linalg.solve`? Vil den største feilen mot originalen være like liten? Vi henter fram de skjulte tallene først når vi skal vurdere resultatet.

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

Bytt `motiv` til `"jevn"` og så til `"flekk"`. Kjør begge vinduene hver gang. Flekk og skarp kant har nøyaktig samme rand. Kan noen av de beregnede gråtonene bli 250 i den ferdige løsningen? Bruk maksimumsprinsippet.

- **Iterasjonsfeil** ser vi ved å sammenligne med direkte løsning på samme gitter. Stopp etter to runder og sjekk også residualen.
- **Diskretiseringsfeil** oppstår når vi erstatter en kontinuerlig ligning med naboregelen. For å undersøke den trenger vi for eksempel et finere gitter med samme fysiske motiv.
- **Modellfeil** kan stå igjen selv med liten residual. Et skarpt skille eller en lys ripe kan bryte med antakelsen om en jevn overgang. Ville du godkjent overflaten ut fra det utfylte bildet alene?
