### Finn feilen før du retter den

Systemet bruker $F=p\lor(q\land\neg s)$. Skriv åtte rader fra 000 til 111. Finn først kravkolonnen $K=(p\lor q)\land\neg s$, så kolonnen for $F$. Marker alle avvik. Kontroller mot [sannhetstabellen](#statements). Hva skiller 011 fra 101?

### Fra sanne rader til en formel

En **literal** er en variabel eller negasjonen av den. I disjunktiv normalform (DNF) kobler vi grupper av literaler med «eller». Inne i hver gruppe bruker vi «og».

Rad 010 krever $\neg p\land q\land\neg s$. Skriver vi ett slikt ledd for hver sann rad i $K$, får vi full DNF.

$$
\begin{aligned}
K\equiv{}&(\neg p\land q\land\neg s)\\
&\lor(p\land\neg q\land\neg s)\\
&\lor(p\land q\land\neg s).
\end{aligned}
$$

Sjekk at hvert ledd treffer nøyaktig én rad. Den kortere formen $(p\land\neg s)\lor(q\land\neg s)$ dekker 110 to ganger. Hvorfor går det bra?

### Rett én linje

`product` lager alle triplene. Vi bruker de sanne radene som en uavhengig kontroll. `!=` betyr «ulik». Forutsi hvilke rader som skrives ut. Rett bare funksjonen. Hvordan kan du vite at ingen tidligere riktige svar ble ødelagt?

```{.pyodide-python}
#| label: discrete-logic-repair
#| task: "Sammenlign funksjonen med alle åtte radene, rett publiseringsregelen og begrunn at alle opprinnelig riktige rader er bevart."
#| feedback-policy: discrete-investigation
from itertools import product

def publiser(p, q, s):
    return p or (q and not s)  # Her er det en feil.

ja = {(0, 1, 0), (1, 0, 0), (1, 1, 0)}
for rad in product([False, True], repeat=3):
    p, q, s = rad
    krav = rad in ja
    if publiser(p, q, s) != krav:
        print(rad, "skal gi", krav)
```

I Python sammenlignes `True` likt med 1 og `False` likt med 0. Prøv også å legge til `or (p and q and not s)` etter rettingen. Et ledd er **overflødig** når vi kan fjerne det uten at en eneste sannhetsverdi endres. Er det nye leddet overflødig? Hva med det siste leddet i full DNF?

::: {.reading-step title="Gå i dybden · Hvor få prøver er nok?"}
To forslag er $p\lor(q\land\neg s)$ og $(p\lor q)\land\neg s$. Et tredje er $(p\land q)\land\neg s$. Velg to rader slik at hvert forslag gir sitt eget par av svar. Forklar hvorfor én rad aldri kan skille alle tre.
:::

::: {.reading-step title="Gå i dybden · Hvilket krav gjelder begge inngangene?"}
En maskin kan startes med nøkkel $a$ eller kort $b$. Vernet $v$ skal være lukket ved begge startmåtene. Sett $(a,b,v)=(1,1,0)$.

- $(a\lor b)\land v=(1\lor1)\land0=0$. Maskinen står.
- $a\lor(b\land v)=1\lor(1\land0)=1$. Her omgår nøkkelen vernet.

Sett bare $a=0$. Begge uttrykk gir nå 0. En enkelt rad der svarene er like, kan altså skjule feilen.
:::
