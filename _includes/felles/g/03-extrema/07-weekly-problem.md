### Sykkelveien · Hvor bør vi måle tettere? {#bike-minimum}

Før kommunen bestemmer seg for asfalt eller et nytt sluk, får dere gjøre fire målinger til. Hvor vil dere måle for å finne bunnen av søkket?

I [uke 2](felles-02-partials.qmd#bike-slopes) trakk vi rette linjer mellom merkene. Men en buet vei kan ha bunnen **mellom** to merker. Bruk første del av dobbeltimen til å prøve flere kurver på de fem opprinnelige målingene. I andre del velger dere hvor målelaget skal gå. Kjør vinduene ovenfra og ned i denne fanen.

#### Kom i gang · Flytt bunnen

Vi måler avstanden $x$ i meter langs kanten og høyden i millimeter. En ingeniør foreslår modellen

$$
H_a(x)=1000+5(x-a)^2.
$$

Tallet $a$ sier hvor mange meter fra start bunnen ligger. De svarte prikkene er simulerte målinger, avrundet til hele millimeter. Hvilken vei vil kurven flytte seg om du øker `a` fra `1.8` til `2.0`? Kjør begge forsøkene. Se først på merket ved 2 m, så på merkene lengst ute.

```{.pyodide-python}
#| label: felles-extrema-bike-minimum
#| task: "Sammenlign fem simulerte høyder i mm med H_a(x) = 1000 + 5*(x - a)**2 for x fra 0 til 4 m. Varier a fra 1.8 til 2.0 m. Skill mellom modellens bunn og laveste målte punkt."
#| feedback-policy: measurement-study
import numpy as np
import matplotlib.pyplot as plt

x = np.array([0, 1, 2, 3, 4])
h = np.array([1016, 1004, 1000, 1007, 1024])
a = 1.8
t = np.linspace(0, 4, 201)

plt.plot(t, 1000 + 5*(t - a)**2, label="Modell")
plt.plot(x, h, "ko", label="Simulerte målinger")
plt.xlabel("Langs kanten (m)")
plt.ylabel("Høyde (mm)")
plt.legend()
plt.show()
```

Gå tilbake til det første forsøket. Hvor godt kan du lese av de to stedene i figuren?

```{.math-exercise}
#| label: felles-extrema-bike-positions
#| partial-credit: true
#| field-labels: Modellens bunnpunkt i meter fra start, Laveste merke i meter fra start
Langs en sykkelvei måler vi avstanden $x$ i meter fra første merke. Modellen gir høyden $H(x)=1000+5(x-1{,}8)^2$ i millimeter for $0\le x\le 4$.
Ved avstandene $0$, $1$, $2$, $3$ og $4$ m er de simulerte høydene henholdsvis $1016$, $1004$, $1000$, $1007$ og $1024$ mm.
Hvor ligger bunnen ifølge modellen? Bruk punktum i desimaltall.
$x=$ _[9/5] m
Hvor ligger det laveste merket ifølge målingene?
$x=$ _[2] m
```

#### Skriv koden · Hvilke kurver passer?

Ved hvert merke trekker vi modellens høyde fra den målte høyden. Vi kaller forskjellen et avvik. Når modellen ligger over målingen, hvilket fortegn får avviket da?

Kommunen vil godta en kurve hvis den bommer med **høyst 1 mm ved hvert merke**. Derfor ser vi på det største avviket uten hensyn til fortegn.

1. Erstatt `pass` med kode som returnerer dette ene tallet. Sammenlign ved de fem avstandene i `x`. `abs` fjerner fortegnet og `np.max` finner det største tallet.
2. Skriv ut alle fem avvikene for `a = 1.8`. Python kan vise mange desimaler. Rund av til én desimal når du fyller inn feltene under. Kan avrunding til nærmeste hele millimeter alene forklare det største avviket?
3. Prøv alle verdiene i `kandidater`. Bruk en løkke. Med `avvik.append(tall)` legger du ett nytt tall bakerst i listen. Tegn største avvik i mm mot `a` i meter. Hvilke plasseringer godtar kommunen? Hvor ligger bunnpunktet på den nye grafen, og hva betyr det for veien?

```{.pyodide-python}
#| label: felles-extrema-bike-fit
#| task: "Skriv storste_avvik(a, x, h) for modellen 1000 + 5*(x - a)**2. Finn største absolutte avvik i mm ved de fem målestedene x, h fra første vindu. Sammenlign 21 plasseringer av bunnen og undersøk grensen på 1 mm."
#| feedback-policy: measurement-study
def storste_avvik(a, x, h):
    pass

print("Prøve (mm)", storste_avvik(1.8, x, h))
kandidater = np.linspace(1.70, 1.90, 21)
avvik = []

# Prøv én kandidat om gangen. Tegn grafen her.
```

```{.math-exercise}
#| label: felles-extrema-bike-deviation
#| partial-credit: true
#| field-labels: Avstand til merket i meter, Største absolutte avvik i millimeter
Langs en sykkelvei står det fem merker med én meters mellomrom. Fra $x=0$ til $x=4$ m har vi målt høydene $1016$, $1004$, $1000$, $1007$ og $1024$ mm i den rekkefølgen.
Modellen gir høyden $H(x)=1000+5(x-1{,}8)^2$ i mm når $x$ er avstanden i meter.
Finn merket der forskjellen mellom målt høyde og modell er størst i absoluttverdi. Bruk punktum i desimaltall.
Merket ligger ved $x=$ _[1] m.
Det største absolutte avviket er _[4/5] mm.
```

#### Åpent forsøk · Hvor vil dere sende målelaget?

Tenk dere at to kurver passer nesten like godt. Vil måleren vise forskjell på dem hvis dere måler nær bunnen? Programmet under prøver tre steder på én kurve. `np.round` runder av høydene til hele millimeter, slik måleren gjør.

```{.pyodide-python}
#| label: felles-extrema-bike-sampling
#| task: "Velg fire målesteder på en 4 m lang kant. Sammenlign minst to mulige bunnpunkt a i H_a(x) = 1000 + 5*(x - a)**2 mm. Undersøk hva måleren kan skille etter avrunding. Begrunn valget og beskriv hva en ny måling kan endre."
#| feedback-policy: measurement-study
import numpy as np

steder = np.array([1.6, 1.8, 2.0])  # m
print("Måleren viser (mm)", np.round(1000 + 5*(steder - 1.8)**2))
```

Velg to ulike verdier av $a$ som kommunen godtar. Lag deres egen liste med fire steder mellom 0 og 4 m. Endre programmet slik at dere kan sammenligne de to kurvene før og etter avrunding. Velg en retning for forsøket, eller prøv en egen idé.

- Flytt noen av målingene fra bunnen og ut på sidene. Hvor ofte viser måleren forskjell på kurvene?
- Dere kan låne en måler som viser tidels millimeter. `np.round(tall, 1)` gir én desimal. Ville dere valgt andre steder med den nye måleren?
- Kanskje søkket er litt slakere eller brattere. Prøv for eksempel 4,9 eller 5,1 i stedet for 5 i modellen. Sjekk først om kurven fortsatt passer med de gamle målingene.

**Gi målelaget** fire avstander og vis hva dere venter å lese av på hvert sted for begge kurvene. Hvilken avlesning ville fått dere til å revurdere hvor bunnen ligger?

[Tilbake til fagstoffet · Minste verdi på et intervall](#one-variable)
