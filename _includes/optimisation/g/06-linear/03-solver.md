### Fra to ulikheter til to lister

Når vi får flere produkter, blir det vanskelig å tegne alle planene. Funksjonen `linprog` i SciPy kan løse modellen direkte. Vi beholder rekkefølgen $x,y$ overalt.

- `A_ub` har én rad per ulikhet av typen $\le$. Raden `[20, 12]` betyr $20x+12y$.
- `b_ub` inneholder grensene i samme rekkefølge som radene.
- `bounds=(0, None)` setter nedre grense 0 og ingen egen øvre grense for hver variabel.

`linprog` **minimerer**. For å få størst mulig $25x+20y$ ber vi om minst mulig $-25x-20y$. Hvilket fortegn venter du da på verdien i `svar.fun`?

```{.pyodide-python}
#| label: optimisation-linear-linprog-solve
from scipy.optimize import linprog

plast = 1800
svar = linprog([-25, -20],
               A_ub=[[1, 1], [20, 12]],
               b_ub=[120, plast],
               bounds=(0, None), method="highs-ipm")

if svar.success:
    x, y = svar.x
    print("Kasser med ølglass og champagneglass", x, y)
    print("Minste verdi i linprog", svar.fun)
    print("Største inntekt i kr", -svar.fun)
    print("Ledige plasser", 120 - (x + y))
    print("Plast igjen i kg", plast - (20*x + 12*y))
else:
    print(svar.message)
```

### Kontroller svaret i den opprinnelige modellen

Når `svar.success` er sann, ligger mengdene i `svar.x`. Vi får $(45,75)$, begge mengdene er positive, og begge slakkene er null. Slike grenser kalles **aktive**. Kontroller inntekten direkte med $25\cdot45+20\cdot75=2625$. Dermed kan vi også sjekke at vi har snudd fortegnet riktig. Ved beregninger med desimaltall kan en slakk som skulle vært null, bli et svært lite tall.

**Prøv mer plast.** Endre `plast` til 1808. Nå kan vi bytte ut én kasse champagneglass med én kasse ølglass. Inntekten øker med 5 kr. Prøv deretter 2500 kg. Med 120 kasser ølglass bruker vi bare 2400 kg. Hvorfor hjelper det ikke med enda mer plast?
