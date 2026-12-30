### Hvem har godkjent rapporten?

På laboratoriet kan enten Ada eller Bo godkjenne en rapport. Det holder at én av dem sier ja. Begge kan også si ja. Hvis noen oppdager en feil, kan de sette på en sperre uten å fjerne godkjenningene.

Et program avgjør om rapporten skal **publiseres**, altså legges ut på nettsiden. Regelen er enkel. Rapporten skal ut hvis den har minst én godkjenning og sperren er av. I alle andre tilfeller skal programmet holde den tilbake.

Et **utsagn** er en påstand som enten er sann eller usann. «Har Ada godkjent rapporten?» er et spørsmål. «Ada har godkjent rapporten» er et utsagn. Vi trenger tre slike utsagn om rapporten akkurat nå.

| Navn | Utsagn | Når verdien er 0 |
|:--|:--|:--|
| $p$ | Ada har godkjent rapporten. | Adas godkjenning mangler. |
| $q$ | Bo har godkjent rapporten. | Bos godkjenning mangler. |
| $s$ | Sperren er på. | Sperren er av. |

Vi skriver 1 for sant og 0 for usant. Leser du sifrene i rekkefølgen $(p,q,s)$, betyr **101** at Ada har godkjent rapporten, Bo har ikke gjort det, og sperren er på. Hva vil du at programmet skal gjøre da?

### Hvor står parentesen?

Vi skriver «eller» som $\lor$, «og» som $\land$ og «ikke» som $\neg$. Da betyr $p\lor q$ at minst én har godkjent. Siden $s$ betyr at sperren er på, betyr $\neg s$ at den er av.

$$
\begin{aligned}
K &= (p\lor q)\land\neg s \\
F &= p\lor(q\land\neg s)
\end{aligned}
$$

$K$ er kravet fra laboratoriet. $F$ er det programmet faktisk sjekker. I begge uttrykk betyr 1 «legg ut rapporten» og 0 «hold den tilbake». Les $F$ fra venstre. Når Ada har sagt ja, er hele «eller»-uttrykket allerede sant. Hvor ble det av sperren?

En **sannhetstabell** viser alle kombinasjonene av sant og usant og hva hvert uttrykk gir. Tre valg med to muligheter hver gir $2\cdot 2\cdot 2=8$ rader. Trykk på knappene for å endre ett siffer om gangen. Start på 000, trykk på $p$ og deretter på $s$. Da står du på 101. Sammenlign de to siste kolonnene. Tegnet $\ne$ markerer radene der svarene er ulike.

{{< include /_includes/discrete/g2024/02-logic/figure.html >}}

På 101 får vi $K=0$ og $F=1$. Slå på $q$ også. På **111** har begge godkjent, men sperren er fortsatt på. Programmet legger ut rapporten også her. Dette er de eneste to avvikene. Med sperren av ser begge reglene bare etter en godkjenning. Med sperren på gir $K$ alltid 0, mens $F$ gir akkurat verdien av $p$.

::: {.reading-step title="Gå i dybden · Hvorfor virker sperren for Bo?"}
Bytt om godkjenningene på 101. Nå har bare Bo sagt ja. Det gir 011, og sperren er fortsatt på, så $\neg s=0$.

- Kravet gir $(0\lor1)\land0=1\land0=0$.
- Programmet gir $0\lor(1\land0)=0\lor0=0$.

I programmet står Bos godkjenning i samme parentes som $\neg s$. Adas godkjenning står utenfor. Hadde vi bare prøvd med Bo, kunne vi lett ha trodd at sperren virket hver gang.
:::

### Se det i Python

Python skriver `True` for sant og `False` for usant. Vi skriver «eller» som `or`, «og» som `and` og «ikke» som `not`. Hvilken linje tror du skriver ut `True` for 101? Kjør koden, bytt så om verdiene til `p` og `q` og forklar forskjellen med navnene Ada og Bo.

```{.pyodide-python}
#| label: discrete-logic-one-row
p, q, s = True, False, True
print("Krav", (p or q) and not s)
print("System", p or (q and not s))
```

I [Tabell og normalform](#truth) bruker vi alle åtte radene til å sjekke at en rettelse virker.
