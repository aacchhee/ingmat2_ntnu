### Hva lover vi?

En rapport skal publiseres akkurat når minst én av to fagpersoner har godkjent den og det ikke ligger en sperre på den. Les kravet høyt. Hvem kan overstyre en sperre?

Et **utsagn** har en sannhetsverdi, sann (1) eller usann (0). «Rapporten er sperret» er et utsagn selv før vi kjenner verdien. «Godkjenn rapporten» er en oppfordring. La $p$ og $q$ stå for hver sin godkjenning og $s$ for sperre.

| Symbol | Lesemåte | Når er uttrykket sant? |
|:--|:--|:--|
| $\neg p$ | negasjon | $p$ er usant |
| $p\land q$ | konjunksjon | begge er sanne |
| $p\lor q$ | disjunksjon | minst ett er sant |
| $p\to q$ | implikasjon | unntatt når $p=1,q=0$ |
| $p\leftrightarrow q$ | ekvivalens | verdiene er like |

La $r$ bety at rapporten publiseres. Kravet er

$$
r\leftrightarrow ((p\lor q)\land\neg s).
$$

I $r\to\neg s$ er publisering **tilstrekkelig** til å vite at sperren er av. Fravær av sperre er **nødvendig** for publisering. Hvorfor er det utilstrekkelig alene? For å avkrefte et løfte «hvis $r$, så $\neg s$» må du finne en publisert, sperret rapport. Upubliserte rapporter bryter aldri dette løftet.

Hver betingelse bestemmer en mengde av rader der den er sann. Fra [forrige kapittel](discrete-01-sets.qmd#sets) svarer $\land$ til snitt, $\lor$ til union og $\neg$ til komplement. Tegn godkjenningene som to sirkler. Utenfor begge finner du radene der ingen har godkjent.

```{.math-exercise}
#| label: discrete-logic-promise
#| field-labels: Antall brudd
Vi lover $p\to q$. I en logg står parene $(p,q)$ i rekkefølgen $00,01,10,11,10$. Hvor mange rader bryter løftet? _[2]
```

Hvilken linje blir usann? Python bruker `not`, `or` og `and`. Implikasjonen $p\to q$ sier det samme som $\neg p\lor q$.

```{.pyodide-python}
#| label: discrete-logic-promise-table
for p in [False, True]:
    for q in [False, True]:
        print(p, q, (not p) or q)
```

Bytt uttrykket i siste kolonne med `p == q`. Finn en rad der de to kolonnene er forskjellige.
