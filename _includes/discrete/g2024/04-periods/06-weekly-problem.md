### Datainnsamling · To årsaker til hull i loggen

Et måleprogram skriver først i felt 3 i et lager med 21 felt, nummerert fra 0 til 20. Det flytter seg ni felt fram mellom hver skriving. To andre prosesser vil bruke den samme datakanalen ved minuttene $2+10i$ og $7+15j$ for ikke-negative heltall $i,j$.

1. Finn perioden i lageret. Kan vi treffe felt 6 og felt 7? Bruk utvidet Euklid til å finne første treff der det finnes. Vis utregningen for hånd.
2. Løs ligningen for samtidige starter. Oppgi første tidspunkt og alle senere tidspunkter. Hvorfor kan ikke en negativ indeks brukes?
3. Begge prosessene bruker kanalen i to minutter. Prøv å flytte den andre starten med ett minutt. Finn så en forskyvning som fjerner all overlapp. Tegn tidslinjen rundt nærmeste passering og bevis at valget holder for hele driften.

Forutsi utskriften. Utvid kontrollen til å sammenligne intervallene, også når den andre prosessen starter først. Undersøk en hel periode på hver side av en periodegrense.

```{.pyodide-python}
#| label: discrete-periods-logger
#| task: "Kontroller feltbesøk og samtidige starter. Utvid til to minutters brukstid og begrunn en forskyvning med restklasser."
#| feedback-policy: discrete-investigation
besok = [(3 + 9*k) % 21 for k in range(22)]
print(besok)
andre = 7
for a in range(2, 91, 10):
    for b in range(andre, 91, 15):
        if a == b:
            print(a, b)
```

**Forklar uten kode.** Hvilken differanse må være delelig med hvilken divisor i hvert problem? Hvorfor bruker vi minste felles multiplum i tidsplanen? Tegn de besøkte feltene med piler mellom dem. I [neste kapittel](discrete-05-graphs.qmd) kan vi følge flere mulige piler fra samme sted.
