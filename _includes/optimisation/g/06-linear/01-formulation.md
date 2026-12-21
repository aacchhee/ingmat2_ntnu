### Hva kan fabrikken velge?

La $x$ være antall kasser med ølglass og $y$ antall kasser med champagneglass. Vi antar at fabrikken får solgt alt den lager. Vi tillater desimaltall. Da betyr $x=45{,}5$ glass nok til 45,5 kasser. Glass til en halv kasse bruker halvparten så mye plass og plast som en full kasse. I [kapittel 7](optimisation-07-dual.qmd#whole-batches) skal vi se hva som skjer når antall enheter må være heltall.

| Per kasse | Ølglass | Champagneglass | Tilgjengelig |
|:---|---:|---:|---:|
| Plass til kasser | 1 | 1 | 120 |
| Plast i kg | 20 | 12 | 1800 |
| Inntekt i kr | 25 | 20 | |

Tallene er valgt for å gjøre regningen enkel. Beløpene i kroner er mye mindre enn i en virkelig fabrikk.

Fabrikken vil **maksimere** inntekten $I(x,y)=25x+20y$. Hver rad med en begrenset ressurs gir en **bibetingelse**. Vi leser tabellen rad for rad og får

$$
\begin{aligned}
x+y &\le 120,\\
20x+12y &\le 1800,\\
x,y &\ge 0.
\end{aligned}
$$

Dette er **lineær programmering**. Både målfunksjonen og uttrykkene i kravene er lineære i variablene. Ordet programmering viser her til planlegging.

### Er det plass til 60 kasser av hver type?

Vi får akkurat plass til 120 kasser. Holder plasten også? **Slakk** er det vi har tilgjengelig minus det vi bruker. Regn ut slakken for plasten før du kjører koden.

```{.pyodide-python}
#| label: optimisation-linear-slack-check
x = 60
y = 60
print("Inntekt i kr", 25*x + 20*y)
print("Ledige plasser", 120 - (x + y))
print("Plast igjen i kg", 1800 - (20*x + 12*y))
```

Plastslakken blir $-120$. Vi mangler 120 kg, så vi kan ikke oppnå inntekten på 2700 kr med denne planen. Prøv å bytte én kasse ølglass mot én kasse champagneglass. Hvert bytte sparer $20-12=8$ kg plast og reduserer inntekten med $25-20=5$ kr.

Vi trenger $120/8=15$ bytter. Antall kasser med ølglass går fra 60 til 45, og antall kasser med champagneglass går fra 60 til 75. Inntekten blir $2700-15\cdot5=2625$ kr. Vi har funnet en plan som går an å gjennomføre. Kan en plan som bruker færre enn 120 plasser gi enda mer?
