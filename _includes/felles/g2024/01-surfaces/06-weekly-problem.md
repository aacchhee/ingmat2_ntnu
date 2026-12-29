### Sykkelveien · Holder det med én tank? {#bike-readings}

Etter regn ligger det en dam på sykkelveien. Kommunen har en vannsuger med en tank på 10 liter. Kan de suge opp alt vannet i én omgang? Dere skal gi dem et anslag og si hvor sikre dere er.

Bruk første del av dobbeltimen til å finne ut hvor dypt vannet er. I andre del velger dere hvordan dere vil anslå antall liter. Jobb gjerne to sammen og bytt på å skrive koden. Kjør vinduene ovenfra og ned i denne fanen.

#### Kom i gang · Hvor er det vått?

Vi ser på et felt som er 4 m langt og 2 m bredt. Vi måler $x$ langs veien og $y$ på tvers. Høydene er **simulerte målinger** i millimeter over et fast referansenivå. Det er 1 m mellom merkene både langs og på tvers av veien. Hver rad i `h` er en tur langs veien. Rad 0 følger kanten, rad 1 midten og rad 2 den andre kanten.

Vannet står 1008 mm over referansenivået. Tror du noen av merkene i rad 0 ligger under vann? Kjør koden. Prikkene viser høyden på asfalten og den blå streken viser vannstanden. Bytt `rad` fra `0` til `1` og så til `2`. Hvor kan du gå tørrskodd hvis du bare trår på merkene?

```{.pyodide-python}
#| label: felles-surfaces-bike-readings
#| task: "Les tre rekker med fem asfalthøyder i mm. x går fra 0 til 4 m og y fra 0 til 2 m. Sammenlign hver rekke med vannstanden 1008 mm. Skill målte punkter fra antakelser mellom punktene."
#| feedback-policy: measurement-study
import numpy as np
import matplotlib.pyplot as plt

x = np.array([0, 1, 2, 3, 4])
h = np.array([[1016, 1004, 1000, 1007, 1024],
              [1020, 1012, 1005, 1009, 1025],
              [1026, 1018, 1011, 1016, 1030]])
vannstand = 1008
rad = 0
print("Høyder (mm)", h[rad])
plt.plot(x, h[rad], "ko")
plt.axhline(vannstand, color="tab:blue")
plt.ylim(998, 1032)
plt.xlabel("Langs veien (m)")
plt.ylabel("Høyde (mm)")
plt.show()
```

Gå tilbake til rad 0. Bruk utskriften til å kontrollere at du leser langs riktig kant.

```{.math-exercise}
#| label: felles-surfaces-bike-lowest
#| field-labels: Avstand fra start, Høydeforskjell
#| partial-credit: true
Ved 0, 1, 2, 3 og 4 m langs sykkelveien er de målte høydene henholdsvis 1016, 1004, 1000, 1007 og 1024 mm.
Hvor langt fra start er det laveste **målte** punktet? _[2] m.
Hvor mange millimeter lavere ligger det enn startpunktet? _[16] mm.
```

#### Skriv koden · Fra høyde til vanndybde

Under vann er dybden forskjellen mellom vannstanden og asfalthøyden. På tørr asfalt skal dybden være null. Hva skal funksjonen gi når asfalten ligger akkurat i vannflaten?

Kjør gjerne prøven før du skriver noe. Du får `None` fordi `pass` bare holder av plassen til koden din.

1. Erstatt `pass` med kode som gir tilbake en dybde for **hvert** punkt. `return` gir resultatet tilbake. Med `np.maximum(a, b)` velger NumPy det største av to tall på hver plass.
2. Kjør prøven med de tre høydene. Det første merket ligger under vann, det neste i vannflaten og det siste over. Undersøk om resultatene gir mening.
3. Bruk funksjonen på hele `h` fra første vindu. Skriv ut dybdene. Tegn først dybdene i rad 0 med `plt.plot`. Legg til de andre radene i samme figur. Gi aksene navn og enheter. Du kan også lage et [fargekart](#heatmap).

```{.pyodide-python}
#| label: felles-surfaces-bike-depths
#| task: "Skriv vanndybde(hoyder, vannstand) for NumPy-tabeller i mm. Tørre punkter skal ha dybde null. Test tre punkter og tegn dybdene langs de tre radene i h ved ulike vannstander. x og h kommer fra første vindu."
#| feedback-policy: measurement-study
import numpy as np

def vanndybde(hoyder, vannstand):
    pass

prove = np.array([1002, 1008, 1014])
print("Prøve (mm)", vanndybde(prove, 1008))

# Bruk h og x fra første vindu. Lag figuren her.
```

Før dere kjører på nytt, gjett hvilke merker som blir tørre hvis vannstanden synker til 1006 mm. Prøv også 1012 mm. Hva kan dere si om vannet **mellom** to merker? Sett vannstanden tilbake til 1008 mm før siste forsøk.

#### Åpent forsøk · Hva skal kommunen ta med?

Regn bare med vannet på feltet. Se bort fra vann som kan renne inn eller ut mens vi tømmer dammen. Et vannlag på 1 mm over 1 m² er 1 liter. Vil tanken holde om det ligger 1 mm vann overalt? Programmet under bruker denne grove gjetningen. Bytt ut gjetningen med et anslag fra målingene ved vannstand 1008 mm.

```{.pyodide-python}
#| label: felles-surfaces-bike-volume
#| task: "Vurder om én tank på 10 liter rommer vannet på et felt på 4 m ganger 2 m. Bruk dybdene fra rutenettet ved vannstand 1008 mm. Erstatt en jevn gjettet dybde med en metode basert på data. Prøv et alternativ og vurder usikkerheten."
#| feedback-policy: measurement-study
areal = 4 * 2          # m²
anslag_mm = 1.0        # foreløpig gjetning
print("Liter", areal * anslag_mm)
```

Velg en vei videre, eller prøv en egen idé.

- Bruk gjennomsnittet av alle dybdene, også nullene. Hva skjer med anslaget hvis vannstanden er 1 mm høyere eller lavere?
- Del feltet i åtte ruter på 1 m². Bruk dybdene i de fire hjørnene til å anslå et volum i hver rute. Hvordan teller dere et hjørne som deles av flere ruter?
- Dere får måle i to nye punkter. Velg stedene og prøv ulike tenkte dybder der. Merk tydelig hva dere har funnet på.

**Vis kommunen** en figur med dybdene og minst to anslag i liter. Hvilken antakelse har mest å si for om tanken holder, og hva anbefaler dere?

[Tilbake til fagstoffet · Kurver og målepunkter](#curves)
