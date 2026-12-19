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

Den beste planen fra [kapittel 6](optimisation-06-linear.qmd#opti-g-hjorner) bruker alle ressursene og lager begge produkter. For å treffe inntekten nøyaktig må vi da ha likhet i begge priskravene. Hvis én kassetype var verdsatt høyere, ville første ulikhet i beviset bli streng.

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

```{pyodide-python}
#| label: opti-g-dual-kontroll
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

Plastprisen forklarer også resultatet med 8 kg ekstra plast i kapittel 6. Så lenge vi kan bruke opp begge ressursene ved å bytte mellom produktene, øker inntekten med $8\cdot 0{,}625=5$ kr. Når alle 120 plassene brukes til ølglass, gir mer plast ingen økning.
