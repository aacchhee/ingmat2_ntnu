::: {.lesson-jumps}
[To avstander](#check-heights) · [Hva skyldes avviket?](#measurement-error) · [Ulike enheter](#physical-increments)
:::

### Hvor langt kan vi bruke samme plan? {#check-heights}

Vi skal anslå høyden langs [sti A](felles-02-partials.qmd#path-slope). Målelaget starter i $P=(3,4)$ på høyden 10,26 m. Først går de 0,3 m øst og 0,4 m nord. Deretter prøver de fem ganger så langt fra samme startpunkt, i samme retning. Alle avstandene i tabellen er i meter.

| Fra $P$ | Øst | Nord | På kartet |
|:---|---:|---:|---:|
| Nær | 0,3 | 0,4 | 0,5 |
| Fjern | 1,5 | 2,0 | 2,5 |

I [kapittel 2](felles-02-partials.qmd#grid-neighbours) brukte vi bare de fire naboene langs aksene for å anslå stigningene. Vi fikk $0{,}06$ mot øst og $-0{,}02$ mot nord, begge i m/m.

Med nøyaktig høyde og nøyaktige deriverte ville vi fått [Taylorpolynomet av første orden](#tangent-plane). Vi setter inn måletallene i stedet. Med $h$ meter øst og $k$ meter nord gir planet vårt høyden

$$
L(h,k)=10{,}26+0{,}06h-0{,}02k.
$$

I det nærmeste punktet får vi $10{,}26+0{,}018-0{,}008=10{,}27$ m. Når vi femdobler begge stegene, hva blir fem ganger så stort? Regn ut den nye høyden før du kjører koden.

```{.pyodide-python}
#| label: felles-taylor-height-estimates
def planhoyde(h, k):
    return 10.26 + 0.06*h - 0.02*k

for faktor in [1, 5]:
    anslag = planhoyde(0.3*faktor, 0.4*faktor)
    print("Avstand (m)", 0.5*faktor, "Anslag (m)", round(anslag, 3))
```

#### Sjekk mot målinger som ble holdt utenfor

Her er tre simulerte kontrollmålinger i meter på hvert sted. Ingen av stedene inngikk i beregningen av planet. Første rad er den samme [kontrollen som i kapittel 2](felles-02-partials.qmd#height-prediction).

| Fra $P$ | 1 | 2 | 3 |
|:---|---:|---:|---:|
| 0,5 m | 10,25 | 10,27 | 10,28 |
| 2,5 m | 10,26 | 10,27 | 10,28 |

Vi regner **måling minus anslag**. Første avlesning nær start gir $10{,}25-10{,}27=-0{,}02$ m. Minustegnet betyr at planet ligger for høyt. Den absolutte feilen mot denne avlesningen er $0{,}02$ m.

Bruk nå gjennomsnittet av tre målinger som sammenligningsverdi. `np.mean` finner gjennomsnittet, og `abs` gir størrelsen uten fortegn. Vil alle tre målingene ligge på samme side av planet begge steder? Kjør først vinduet over.

```{.pyodide-python}
#| label: felles-taylor-height-residuals
import numpy as np

def kontroller(faktor, malt):
    anslag = planhoyde(0.3*faktor, 0.4*faktor)
    avvik = np.mean(malt) - anslag
    spenn = max(malt) - min(malt)
    print("Avstand (m)", 0.5*faktor)
    print("Avvik (mm)", round(1000*avvik, 1))
    print("Absolutt avvik (mm)", round(1000*abs(avvik), 1))
    print("Spenn i målingene (mm)", round(1000*spenn, 1))

kontroller(1, [10.25, 10.27, 10.28])
kontroller(5, [10.26, 10.27, 10.28])
```

Bytt bare den første avlesningen fra `10.25` til `10.27`. Skifter avviket fortegn? Hvorfor endrer ingen av anslagene seg?

### Hva skyldes avviket? {#measurement-error}

- **Tilnærmingsfeil.** Selv med perfekte målinger kan bakken bøye av fra tangentplanet. For en glatt flate beskriver [andregradsleddene](#second-order-several) hvordan krumningen bidrar. Femdobler vi begge stegene, blir hvert ledd med $h^2$, $hk$ eller $k^2$ ganget med 25.
- **Måleusikkerhet.** Avlesningene varierer. Også starthøyden og naboene kan være målt litt feil. Spennet i tre målinger sier noe om variasjonen, men gir ingen sikker feilgrense. En feil i nullpunktet kan for eksempel flytte alle tre avlesningene like mye.

Det observerte avviket omfatter også feilen ved å anslå stigningene fra naboer flere meter unna. Vi kan derfor ikke lese av det matematiske [restleddet](#taylor-error) direkte. Hvilket av de to stedene gir tydeligst grunn til å måle tettere?

### Hva betyr mest når enhetene er ulike? {#physical-increments}

En plate varmes opp mens luft strømmer forbi. Vi vil holde temperaturen stabil. Rundt 100 W og 2 m/s har vi målt disse endringene etter at temperaturen har stabilisert seg.

| Endring alene | Temperaturendring |
|:---|---:|
| 10 W mer effekt | $+2$ °C |
| 1 m/s høyere lufthastighet | $-3$ °C |

La $P$ være effekten i watt og $v$ lufthastigheten i m/s. Vi anslår $T_P\approx 2/10=0{,}2$ °C per watt og $T_v\approx -3$ °C per m/s. Vi kan ikke sammenligne 0,2 og 3 direkte. Hvor mye kan vi faktisk endre hver innstilling?

Øker vi effekten med 5 W og lufthastigheten med 0,2 m/s, får vi to bidrag i **samme enhet**. Det første er $0{,}2\cdot5=1$ °C. Regn ut det andre. Blir platen varmere eller kaldere?

Erstatt `pass` med en linje som returnerer den samlede temperaturendringen. Prøv så å endre bare fartsøkningen. Hvor stor må den være for at de to bidragene skal oppheve hverandre ifølge modellen?

```{.pyodide-python}
#| label: felles-taylor-temperature-change
#| task: "Bruk de to målte stigningene og endringene i watt og meter per sekund til å anslå samlet temperaturendring i grader. Undersøk hvordan økt lufthastighet kan veie opp for økt effekt."
#| feedback-policy: measurement-study
def temperaturendring(watt, fart):
    per_watt = 0.2
    per_fart = -3
    pass

print("Endring (°C)", temperaturendring(5, 0.2))
```

I [Basic python](#basicpython) bruker du den samme summen av bidrag når du lager et anslag med tangentplanet.
