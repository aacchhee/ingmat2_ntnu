### Kan laboratoriet nøye seg med ett verktøy?

Tenk deg at du skal velge hvilke programmer et laboratorium skal beholde. Laboratoriet må kunne åpne fire filtyper, kalt 1, 2, 3 og 4. Du kan velge blant tre verktøy. P leser type 1 og 2. Q leser 2 og 3. R leser 1, 3 og 4. Dette er alle kombinasjonene som virker. Du kan ikke gjøre om filene til en annen type.

En kollega sier at dere kan åpne alle filene. En annen lurer på om dere da kan klare dere med ett verktøy. Hva vil du svare?

1. Tegn en tabell med en rad per filtype og en kolonne per verktøy. Sett `1` der verktøyet kan lese filtypen og `0` ellers.
2. La $L(t,v)$ bety at verktøy $v$ leser type $t$. Bruk $\forall$ for «alle» og $\exists$ for «det finnes». Skriv først at hver filtype har en leser. Skriv så at ett verktøy leser alle typene. Skriv også negasjonen av den første påstanden, altså hva det betyr at den er usann.
3. Pek ut en leser for hver type. Undersøk deretter om du for hvert verktøy kan finne en type det ikke leser. Må det være den samme typen for alle tre?

### Hvilket spørsmål svarer koden på?

I `stotte` finner du mengden av filtyper hvert verktøy kan åpne. Funksjonen `kan(t, v)` sjekker om type `t` står i mengden for verktøy `v`. `any` spør om minst ett svar er sant og `all` om alle er sanne. Les den siste linjen innenfra. Hva sjekker den for P? Hvilket svar venter du når den har prøvd alle verktøyene?

```{.pyodide-python}
#| label: discrete-proof-tools
#| task: "Skill mellom en felles leser og en leser per filtype. Sammenlign kvantorene med løkkene og kontroller mot tabellen."
#| feedback-policy: discrete-investigation
typer = [1, 2, 3, 4]
stotte = {"P": {1, 2}, "Q": {2, 3}, "R": {1, 3, 4}}

def kan(t, v):
    return t in stotte[v]

print(any(all(kan(t, v) for t in typer) for v in stotte))
```

Vi ville sjekke om hver filtype kan leses. Endre den siste linjen slik at den svarer på det spørsmålet. Sammenlign med tabellen din.

Skriv med egne ord hvorfor én felles leser alltid gir en leser for hver type. Bruk filtypene på laboratoriet til å forklare hvorfor det kan gå galt å snu argumentet.

::: {.reading-step title="Gå i dybden · Hva om et verktøy svikter?"}
Hvor få verktøy kan vi klare oss med? Type 4 gjør at vi må beholde R. R mangler type 2, så R alene holder ikke. Både P og Q kan lese type 2, og R tar resten. Dermed er to verktøy nok, og vi vet hvorfor ett er for lite.

Behold nå alle tre og tenk deg at ett vilkårlig verktøy kan svikte. Type 1 har P og R, type 2 har P og Q, og type 3 har Q og R. Type 4 har bare R. Det holder å gi enten P eller Q støtte for type 4. Da har hver type minst to lesere, så én kan falle ut uten at vi mister tilgang til noen filtype.
:::
