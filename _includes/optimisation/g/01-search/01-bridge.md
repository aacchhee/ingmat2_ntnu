### To spenn over elva

Elva er 30 meter bred. Setter vi pilaren 10 meter fra venstre bredd, blir det ene spennet 10 meter og det andre 20 meter. Flytter vi pilaren én meter mot høyre, blir det første spennet lengre og det andre kortere.

![](/_includes/optimisation/g/01-search/bridge.svg){fig-alt="Bru med en pilar ti meter fra venstre bredd. Spennene er ti og tjue meter." width=544}

Lange spenn kan bli dyre. Vi prøver en enkel modell der kostnaden for hvert spenn er proporsjonal med kvadratet av lengden. I valgte kostnadsenheter får vi

$$
K(x)=x^2+(30-x)^2.
$$

Ved $x=10$ blir kostnaden $10^2+20^2=500$. Hva tror du skjer om vi flytter pilaren fem meter mot høyre?

### Regn ut hva flyttingen sparer

Det korte spennet øker fra 10 til 15 meter. Kostnaden øker med $15^2-10^2=125$. Det lange spennet blir fem meter kortere. Der sparer vi $20^2-15^2=175$. Til sammen sparer vi $175-125=50$. Hvorfor betyr det mer å korte inn det lange spennet enn det koster å forlenge det korte?

I løkken `for x in [10, 15, 20]:` får `x` én verdi om gangen. Første gang er `x` lik 10. Da regner `kostnad(10)` ut 500, og den innrykkede linjen skriver ut 10 og 500. Hva vil den skrive ut når `x` blir 15?

```{.pyodide-python}
#| label: optimisation-search-span-cost
def kostnad(x):
    return x**2 + (30-x)**2

for x in [10, 15, 20]:
    print("Plassering i meter", x, "  Kostnad", kostnad(x))
```

Når spennene er like lange, får vi 450. Begge de andre plasseringene gir 500. Vi kan kontrollere alle plasseringene på én gang. Vi ganger ut og fullfører kvadratet. For å få $(x-15)^2$ må vi legge til $15^2$ inne i parentesen. Det vi legger til, trekker vi også fra.

$$
\begin{aligned}
K(x)&=2x^2-60x+900\\
&=2(x^2-30x+225)\\
&\quad+900-2\cdot225\\
&=2(x-15)^2+450.
\end{aligned}
$$

Kvadratet er aldri negativt og blir null akkurat når $x=15$. Dermed er 450 den laveste kostnaden i modellen.

### Hvilke valg er tillatt?

- **Variabelen** $x$ er plasseringen vi kan velge.
- **Parameteren** 30 er bredden på elva. Den er gitt når vi skal finne plasseringen.
- **Målfunksjonen** $K$ gir kostnaden vi vil gjøre minst mulig.
- **Bibetingelsene** er krav valget må oppfylle. Hvis begge spenn må være minst 8 meter, får vi $x\ge 8$ og $30-x\ge 8$.

Begge krav må holde samtidig. Det **tillatte området** er snittet av de to områdene, altså intervallet $[8,22]$. Hakeparentesene betyr at begge endepunktene er med.

Anta nå at båtene trenger minst 18 meter fri bredde til høyre for pilaren. Da krever vi også $30-x\ge 18$. Hvilke plasseringer er igjen? Prøv de hele metertallene ved å endre listen i koden.

Vi får $8\le x\le12$. Plasseringen nærmest 15 er nå $x=12$, så den beste tillatte plasseringen ligger på randen. Kravet øker kostnaden til $12^2+18^2=468$. For ei virkelig bru ville vi også trengt opplysninger om blant annet grunnforhold, laster og materialer.
