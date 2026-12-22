### Sykkelveien · Hvor langt holder en rett linje? {#bike-error}

Asfaltlaget vil bruke en to meter lang føringsskinne for å forme kanten av sykkelveien. Skinnen består av rette stykker som kan vinkles der de møtes på en støtte. Hvor mange støtter trenger vi for å følge en buet vei med høyst 1 mm feil?

Bruk første del av dobbeltimen til å finne ut hvor langt vi kommer med en vannrett linje. I andre del får dere plassere støttene selv og la skinnen skrå. Kjør vinduene ovenfra og ned i denne fanen.

#### Kom i gang · Les av laseren

Vi bruker kurven fra [uke 3](felles-03-extrema.qmd#bike-minimum). Nå måler vi avstanden $s$ i meter **fra bunnen** mot høyre. Da er høyden på veien $H(s)=1000+5s^2$ mm. Tangenten i bunnen er vannrett og ligger i høyden 1000 mm.

For å finne ut hvor mye veien stiger, setter vi en vannrett laser 1000 mm over bunnen. Blir det mer eller mindre plass opp til strålen når du går mot høyre? Kjør først med `s = 0`. Prøv så `0.2`, `0.4`, `0.5` og `1.0`.

```{.pyodide-python}
#| label: felles-taylor-bike-error
#| task: "En vannrett laser ligger 2000 mm over referansenivået. Varier avstanden s i meter fra bunnen. Undersøk når klaringen over veien med høyde 1000 + 5*s**2 mm blir mindre enn 999 mm."
#| feedback-policy: measurement-study
s = 0  # m
laser = 2000  # mm
hoyde = 1000 + 5*s**2
print("Klaring opp til strålen (mm)", laser - hoyde)
```

Når veien ligger 1 mm over tangenten, er det 999 mm igjen opp til laseren. Hvilke to forsøk ligger på hver sin side av denne grensen?

```{.math-exercise}
#| label: felles-taylor-bike-laser-interval
#| field-labels: Siste avstand med minst 999 mm klaring, Første avstand med under 999 mm klaring
#| partial-credit: true
En sykkelvei har høyde $1000+5s^2$ mm. Her er $s$ vannrett avstand i meter mot høyre fra bunnen.
En laserstråle ligger 2000 mm over samme referansenivå. Vi måler ved $s=0$, $0{,}2$, $0{,}4$, $0{,}5$ og $1$ m.
Ved hvilket av disse punktene er det for siste gang minst 999 mm opp til strålen? $s=$ _[2/5] m
Ved hvilket punkt er det for første gang mindre enn 999 mm opp til strålen? $s=$ _[1/2] m
```

#### Skriv koden · Hvor slutter tangenten å være god nok?

[Restleddet](#taylor-error) er høyden i modellen minus høyden på tangenten. Her vokser det fra null når vi går mot høyre. Hvordan kan vi finne stedet der det passerer 1 mm?

1. Erstatt `pass` med kode som returnerer restleddet i mm for hver avstand i `s`. Kontroller resultatet ved bunnen og ved ett av stedene du prøvde med laseren.
2. Finn det første punktet der restleddet er større enn 1 mm og punktet rett før. Skriv kode som skriver ut begge avstandene. Du kan bruke en løkke og stoppe ved første overskridelse med `break`.
3. Prøv 10, 100 og 1000 like lange steg på én meter. Skriv ut hvor bredt intervallet mellom punktene er i hvert forsøk. Vent med å runde av til du skal vise tallene.

```{.pyodide-python}
#| label: felles-taylor-bike-bracket
#| task: "Skriv restledd(s) for H(s) = 1000 + 5*s**2 mm og tangenten ved s = 0. Finn siste punkt med høyst 1 mm feil og første med større feil. Sammenlign intervallene med 10, 100 og 1000 steg på én meter."
#| feedback-policy: measurement-study
import numpy as np

def restledd(s):
    pass

print("Prøve (mm)", restledd(np.array([0, 0.4, 0.5])))
antall_steg = 10
s = np.linspace(0, 1, antall_steg + 1)

# Finn punktene på hver side av grensen her.
```

Ligger den eksakte grensen i alle tre intervallene deres? Hva har dere lært om modellen, og hva må måles ute på veien?

```{.math-exercise}
#| label: felles-taylor-bike-laser-limit
#| vars: s
#| field-labels: Avstand til laserstrålen i millimeter, Avstand fra bunnen i meter
#| partial-credit: true
La $s$ være vannrett avstand i meter mot høyre fra bunnen av en sykkelvei.
Modellen gir veihøyden $1000+5s^2$ mm. En vannrett laserstråle ligger 2000 mm over samme referansenivå.
Skriv den loddrette avstanden fra veien opp til strålen som et uttrykk i $s$.
$d(s)=$ __[1000-5*s**2] mm
Hvor langt fra bunnen er det akkurat 999 mm opp til strålen? Svar eksakt. Du kan skrive `sqrt(3)` for $\sqrt{3}$.
$s=$ _[sqrt(1/5)] m
```

#### Åpent forsøk · Hvor skal støttene stå?

Legg én støtte i hver ende av strekningen fra 0 til 2 m. På hver støtte skal skinnen ligge i høyden $H(s)$, og mellom støttene skal den være rett. Vil skinnen ligge over eller under veien mellom støttene? Sammenlign med tangenten. Hvor tror dere avstanden blir størst?

Her er en første prøve med to støtter og bare fem steder å kontrollere. `np.interp` trekker rette linjer mellom støttepunktene og finner høyden på skinnen ved hvert sted i `s`.

```{.pyodide-python}
#| label: felles-taylor-bike-rail
#| task: "Plasser støtter fra 0 til 2 m, med begge endepunktene med. Hvert skinnestykke er rett og følger støttehøydene fra H(s) = 1000 + 5*s**2 mm. Sammenlign plasseringer ved å beregne største loddrette avvik i absoluttverdi, også mellom støttene. Vurder kravet på 1 mm."
#| feedback-policy: measurement-study
import numpy as np

s = np.linspace(0, 2, 5)
stotter = np.array([0.0, 2.0])
skinne = np.interp(s, stotter, 1000 + 5*stotter**2)
print("Høyde på skinnen (mm)", skinne)
```

Skriv kode som finner det største loddrette avviket uten hensyn til fortegn. Finn også hvor det oppstår. Prøv flere plasseringer med støttene i stigende rekkefølge. Øk antallet kontrollpunkter fra 5 til 501. Hvorfor kan dere bli lurt hvis dere bare kontrollerer ved støttene? Velg selv hva dere vil undersøke videre.

- Bruk så få støtter som mulig. Hva skjer når dere flytter én støtte vekk fra en jevn fordeling?
- Skjøten etter det første stykket ligger fast ved 0,6 m. Der må dere ha en støtte. Hvordan vil dere plassere resten?
- Hva endrer seg hvis asfaltlaget kan godta 2 mm feil, eller setter grensen til 0,5 mm?

**Vis asfaltlaget** en figur av avviket langs skinnen for to forslag. Hvor vil dere sette støttene, og hvordan vil dere sjekke at dere ikke har oversett et større avvik mellom punktene?

[Tilbake til fagstoffet · Restledd og feil](#taylor-error)
