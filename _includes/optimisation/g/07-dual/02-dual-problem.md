### To spørsmål om den samme fabrikken

I **primalproblemet** velger fabrikken mengder for å få høyest mulig inntekt. I **dualproblemet** velger vi ressurspriser for å finne den laveste øvre grensen av typen vi nettopp fant.

**Produksjonsplan.** Maksimer $25x+20y$ med $x,y\ge 0$ og kravene

$$
\begin{aligned}
x+y&\le 120,\\
20x+12y&\le 1800.
\end{aligned}
$$

**Ressurspriser.** Minimer $120u+1800v$ med $u,v\ge 0$ og kravene

$$
\begin{aligned}
u+20v&\ge 25,\\
u+12v&\ge 20.
\end{aligned}
$$

**Slik lager du dualproblemet for denne formen.** Hvert ressurskrav får én pris. Gang hver kapasitet med prisen og legg sammen for å få målet. Les deretter én produktkolonne om gangen. Den første kassetypen krever én plass og 20 kg plast, så det første priskravet blir $u+20v\ge 25$. Den andre kolonnen gir det andre kravet.

### Finn prisene

Den beste planen fra [kapittel 6](optimisation-06-linear.qmd#best-corner) bruker alle ressursene og lager begge produkter. For å treffe inntekten nøyaktig må vi da ha likhet i begge priskravene. Hvis én kassetype var verdsatt høyere, ville første ulikhet i beviset bli streng.

$$
\begin{gathered}
u+20v=25,\\
u+12v=20.
\end{gathered}
$$

Trekk den andre ligningen fra den første. Vi får $8v=5$, altså $v=0{,}625$ kr per kg. Dermed er $u=20-12v=12{,}50$ kr per plass.

### Kontroller hele regnestykket

Vi har to måter å komme fram til samme beløp på. Fabrikken kan selge glassene eller selge ressursene. Vi setter inn mengdene fra planen og de to prisene vi nettopp fant.

| Inntekt fra glass | Kroner |
|:---|---:|
| Ølglass, $45\cdot25$ | 1125 |
| Champagneglass, $75\cdot20$ | 1500 |
| **Til sammen** | **2625** |

| Verdi av ressursene | Kroner |
|:---|---:|
| Plasser, $120\cdot12{,}50$ | 1500 |
| Plast, $1800\cdot0{,}625$ | 1125 |
| **Til sammen** | **2625** |

Det er ikke nødvendig at enkeltradene stemmer overens. Den første tabellen deler inn etter produkt, den andre etter ressurs. Det viktige er at den tillatte planen oppnår hele den øvre grensen.

### Sjekk begge sider i Python

Hva bør forskjellen mellom tilbudet og inntekten være? Kjør kontrollen. Prøv så å sette `v = 0.50` uten å endre `u`. Kan vi fortsatt bruke tilbudet som en øvre grense?

```{.pyodide-python}
#| label: optimisation-dual-both-sides
x, y = 45, 75
u = 12.50
v = 0.625

plan_ok = x >= 0 and y >= 0 and x + y <= 120 and 20*x + 12*y <= 1800
priser_ok = u >= 0 and v >= 0 and u + 20*v >= 25 and u + 12*v >= 20
inntekt = 25*x + 20*y
tilbudssum = 120*u + 1800*v

print("Tillatt plan", plan_ok)
print("Tillatte priser", priser_ok)
print("Inntekt og tilbud i kr", inntekt, tilbudssum)
print("Forskjell i kr", tilbudssum - inntekt)
```

Med de opprinnelige prisene er begge kontrollene sanne. Fabrikken kan oppnå 2625 kr, og prisene beviser at den høyst kan oppnå 2625 kr. Dermed er både planen og prisene optimale. Ved den lavere plastprisen bryter vi priskravene, og beviset faller bort.

At en tillatt plan gir høyst verdien av ethvert tillatt pristilbud, kalles **svak dualitet**. For et lineært problem med en endelig optimal løsning har dualproblemet samme optimale **verdi**. Det kalles **sterk dualitet**. Variablene kan måle helt forskjellige ting. Her måler vi kasser på den ene siden og priser på den andre.

### Hva er ekstra kapasitet verdt?

Plastprisen forklarer også resultatet med 8 kg ekstra plast i kapittel 6. Så lenge vi kan bruke opp begge ressursene ved å bytte mellom produktene, øker inntekten med $8\cdot 0{,}625=5$ kr. Når alle 120 plassene brukes til ølglass, gir mer plast ingen økning.

Prisene $u=12{,}50$ og $v=0{,}625$ kalles **skyggepriser**. En skyggepris viser hvor raskt den største inntekten endrer seg når vi endrer mengden av én ressurs. For å regne med den samme prisen for en hel ekstra enhet må hele endringen ligge i området der prisen gjelder. `linprog` finner skyggeprisene sammen med planen. De ligger i `svar.ineqlin.marginals`, i samme rekkefølge som radene i `A_ub`. Koden løser modellen fra [fane 6.3](optimisation-06-linear.qmd#linprog) på nytt. Kjør den og endre så `plasser` til 121. Hvor mye øker inntekten?

```{.pyodide-python}
#| label: optimisation-dual-shadow-prices
from scipy.optimize import linprog

plasser = 120
svar = linprog([-25, -20],
               A_ub=[[1, 1], [20, 12]],
               b_ub=[plasser, 1800],
               bounds=(0, None), method="highs-ipm")

x, y = svar.x
print("Kasser med ølglass og champagneglass", x, y)
print("Største inntekt i kr", -svar.fun)
print("Marginalverdier for plass og plast", svar.ineqlin.marginals)
```

Marginalverdiene er $-12{,}5$ og $-0{,}625$. De har motsatt fortegn av $u$ og $v$ fordi `linprog` minimerer $-25x-20y$. Med 121 plasser lager vi 43,5 kasser ølglass og 77,5 kasser champagneglass. Inntekten blir 2637,50 kr, altså $u=12{,}50$ kr mer. Prisene gjelder bare så lenge den beste planen bruker opp begge ressursene. Med 1800 kg plast skjer det mellom 90 og 150 plasser. Med 120 plasser skjer det mellom 1440 og 2400 kg plast. Sammenlign inntektene ved 149, 150 og 151 plasser. Hva er den siste ekstra plassen verdt når vi allerede har 150? Ressursprisene $u$ og $v$ spiller samme rolle som Lagrange-multiplikatoren $\lambda$ i [kapittel 5](optimisation-05-constraints.qmd#lagrange). Begge forteller hvor raskt den beste verdien endrer seg når vi endrer høyre side av et krav.
