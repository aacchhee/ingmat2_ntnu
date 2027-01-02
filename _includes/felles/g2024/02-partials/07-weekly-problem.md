### Sykkelveien · Hvilken vei renner vannet? {#bike-slopes}

Etter regn blir det liggende en dam langs kanten av sykkelveien. Kommunen vil gjerne lede vannet til et sluk som allerede er der. Kan vi klare det ved å heve veien litt på ett sted?

Kjør vinduene ovenfra og ned i denne fanen.

#### Kom i gang · Flytt ett merke

Vi følger kanten av sykkelveien fra [kapittel 1](felles-01-surfaces.qmd#bike-readings). De fem høydene er simulerte målinger i millimeter. Vi antar at kanten er rett mellom nabomerkene og at vannet bare renner langs kanten.

Vi måler avstand fra starten av veistykket. Sluket ligger ved 1 m. Vi kan legge litt ny asfalt ved 2 m. En dråpe lander halvveis mellom sluket og merket ved 2 m. Hvilken vei tror du den renner? Kjør koden med `loft = 0`. Bytt så til `loft = 5`. Følg dråpen i begge figurene. Når linjene ligger oppå hverandre, ser du bare den siste.

```{.pyodide-python}
#| label: felles-partials-bike-slopes
#| task: "Følg en vanndråpe fra x = 1.5 m langs en kant av rette linjestykker. Det er sluk ved 1 m. Sammenlign høydene før og etter et løft på 5 mm ved 2 m. Forklar hvilken vei vannet renner."
#| feedback-policy: measurement-study
import numpy as np
import matplotlib.pyplot as plt

x = np.array([0, 1, 2, 3, 4])                 # m
h = np.array([1016, 1004, 1000, 1007, 1024])  # mm
loft = 0                                      # mm
ny = h.copy()
ny[2] = h[2] + loft

plt.plot(x, h, "o--", label="Før")
plt.plot(x, ny, "o-", label="Etter")
plt.axvline(1, color="black", label="Sluk")
plt.xlabel("Langs kanten (m)")
plt.ylabel("Høyde (mm)")
plt.legend()
plt.show()
```

`h.copy()` gir oss en kopi slik at vi beholder de opprinnelige høydene i `h`. Sjekk fortegnene på de to ytterste strekningene før vi legger asfalt.

```{.math-exercise}
#| label: felles-partials-bike-height-changes
#| partial-credit: true
#| field-labels: Høydeendring første meter, Høydeendring siste meter
Langs en sykkelvei er det ett merke for hver meter fra $x=0$ til $x=4$ m. De fem simulerte høydene er 1016, 1004, 1000, 1007 og 1024 mm i denne rekkefølgen.
Gå i retning av økende $x$. Finn høydeendringen med fortegn på den første og den siste meteren.
Fra 0 til 1 m _[-12] mm
Fra 3 til 4 m _[17] mm
```

#### Skriv koden · Hvor mye må vi løfte?

Kommunen krever minst 1 mm fall per meter **mot sluket** på hver strekning. Vi regner stigning fra venstre mot høyre ved å dele høydeendringen i mm på avstanden i m. Hvilket fortegn må stigningen ha til venstre for sluket? Hva med til høyre?

1. Erstatt `pass` med kode som returnerer alle stigningene i mm/m. `np.diff` finner forskjellen mellom hvert nabopar ved å trekke det første tallet fra det neste. Hvor mange stigningstall får du fra fem høyder?
2. Kontroller funksjonen med prøven i vinduet. Den første strekningen er dobbelt så lang som den andre. Hva venter du å se hvis du bytter ut alle høydene med samme tall?
3. Skriv en løkke som prøver å heve merket ved 2 m med 0, 1, 2 og så videre opp til 8 mm. `range(9)` gir heltallene fra 0 til og med 8. Lag en ny kopi av `h` for hver runde. Skriv ut løftet og stigningene på én linje per forsøk. Hvilke løft oppfyller kravet på alle fire strekningene?

```{.pyodide-python}
#| label: felles-partials-bike-gradient-test
#| task: "Skriv stigning(x, hoyder) for avstander i m og høyder i mm. Test ulike intervallengder. Prøv løft på 0 til 8 mm ved 2 m i profilen x, h fra første vindu. Undersøk kravet om minst 1 mm/m fall mot sluket ved 1 m på alle strekninger."
#| feedback-policy: measurement-study
import numpy as np

def stigning(x, hoyder):
    pass

avstander = np.array([0, 2, 3])
hoyder = np.array([10, 6, 9])
print("Prøve (mm/m)", stigning(avstander, hoyder))

# Skriv løkken her. Bruk x og h fra første vindu.
```

Bruk raden for 5 mm som kontroll. Er det én bestemt stigning akkurat i bunnen når to rette stykker møtes der?

```{.math-exercise}
#| label: felles-partials-bike-drainage
#| partial-credit: true
#| field-labels: Stigning fra én til to meter, Stigning fra to til tre meter, Avstand til bunnen
Langs kanten av en sykkelvei står fem merker med én meters vannrett avstand. Det første står ved $x=0$ m. Etter asfaltering er høydene 1016, 1004, 1005, 1007 og 1024 mm i denne rekkefølgen. Kanten følger en rett linje mellom hvert par av nabomerker.
Finn stigningen med fortegn på hver side av merket ved 2 m.
Fra 1 til 2 m _[1] mm/m
Fra 2 til 3 m _[2] mm/m
Hvor langt fra start ligger bunnen av søkket nå? _[1] m
```

#### Åpent forsøk · Hva skal asfaltlaget gjøre?

Maskinen kan legge 1 mm for lite, treffe nøyaktig eller legge 1 mm for mye ved 2 m. Programmet under ser på én bestilling og én mulig feil. Tror dere det minste løftet som virket i forrige forsøk, fortsatt er et godt valg?

```{.pyodide-python}
#| label: felles-partials-bike-tolerance
#| task: "Velg en plan for avrenning med minst 1 mm/m fall mot sluket på hver strekning. Ved 2 m kan faktisk løft avvike fra bestillingen med −1, 0 eller 1 mm. Bruk x, h og stigning fra tidligere vinduer. Sammenlign to planer og finn et svakt punkt."
#| feedback-policy: measurement-study
bestilt = 5  # mm
feil = 0     # mm
forsok = h.copy()
forsok[2] += bestilt + feil
print("Høyder (mm)", forsok)
```

Utvid koden slik at dere kan sammenligne minst to planer. Hvis ingen bestilling tåler alle tre utfallene, vis hvorfor. Velg selv hva dere vil undersøke.

- Test alle tre utfallene for hver bestilling fra 1 til 8 mm. Hvor er fallet minst i det vanskeligste tilfellet?
- Asfaltlaget kan også heve merket ved 3 m for hånd med 1, 2 eller 3 mm. Anta at de treffer nøyaktig der. Hvor lite ekstra arbeid kan dere klare dere med?
- Sammenlign asfaltering med å flytte sluket til et annet merke uten å endre høydene. Hva må dere vite om kostnadene før dere kan velge?

**Vis asfaltlaget** en tabell eller figur som viser hvor vannet renner. Hva anbefaler dere, og hvilken måling ville dere ha sjekket først etter arbeidet?

[Tilbake til fagstoffet · Gjennomsnittlig stigning](#east-profile)
