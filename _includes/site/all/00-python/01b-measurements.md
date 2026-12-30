**Jeg har måledata. Hvordan …?** Åpne spørsmålet som passer. Hvert kodevindu kan kjøres for seg med **Shift + Enter**. Alle målingene er simulerte. Bytt gjerne ut tallene med dine egne.

::: {.lesson-jumps}
[Fra fil til graf](#measurement-data) · [Undersøk målingene](#measurement-analysis) · [Rutenett og modeller](#measurement-models) · [Feilsøking](#measurement-debugging)
:::

### Fra fil til graf {#measurement-data}

::: {.reading-step #measurement-csv title="Hvordan leser jeg en CSV-fil?"}
**Hva var vannstanden etter 2 s?** Les først den øverste linjen i teksten. Kolonnen `tid_s` gir sekunder, og `nivaa_cm` gir centimeter. Semikolon skiller kolonnene. Komma er desimaltegn.

Kjør først med `filnavn = ""`. Da bruker vi teksten i kodevinduet. `StringIO` lar NumPy lese teksten som en fil. Vi bytter desimalkomma med punktum før vi leser tallene.

```{.pyodide-python}
#| label: guide-python-read-csv
#| files: true
from io import StringIO
from pathlib import Path
import numpy as np

filnavn = ""
tekst = """tid_s;nivaa_cm
0;10,0
2;12,5
5;13,0
6;11,0"""

if filnavn:
    tekst = Path(filnavn).read_text(encoding="utf-8-sig")

fil = StringIO(tekst.replace(",", "."))
data = np.genfromtxt(fil, delimiter=";", skip_header=1, ndmin=2)
print("Rader og kolonner:", data.shape)
print(data[:2])
```

`skip_header=1` hopper over linjen med navn. Sjekk at `shape` viser fire rader og to kolonner. Finn raden med 2 s i utskriften og sammenlign med teksten.

**Prøv selv.** Legg til `9;12,0` på en ny linje før de tre siste anførselstegnene. Hva endrer seg i `shape`?

**Egne CSV-filer i nettleseren.** Åpne **Filer** over koden. Velg én eller flere filer med **Åpne filer**, eller dra dem inn i feltet **Slipp filer her**. Bruk UTF-8 og samme kolonner som i eksemplet. Python får en kopi av hver fil.

Skriv navnet fra listen i koden, for eksempel `filnavn = "vann.csv"`, og kjør på nytt. Du kan lese en annen fil ved å endre navnet. Åpner du samme fil to ganger, kan den nye kopien hete `vann-2.csv`.

**Hva skjer når jeg kommer tilbake?** Nettleseren tar vare på CSV-filene for dette verkstedet i samme emne og nettleserprofil. Filene er der når du laster siden på nytt eller starter Python på nytt. Kjør lesekoden igjen for å få tallene inn i `data`.

**Hvor mye plass har jeg?** Hver CSV-fil kan være opptil 10 MiB. **Brukt plass** viser hvor mye av de 50 MiB du har brukt på siden. Hvis **Filer** varsler om midlertidig lagring, må du laste ned endringene før du forlater siden eller starter Python på nytt.

**Deler du maskin med andre?** Andre som bruker samme nettleserprofil, kan åpne filene. Kryss av for kopiene, velg **Slett** og bekreft før du går. Da fjernes også de lagrede kopiene i nettleseren. Originalene på maskinen ligger fortsatt der.

**Får du `nan` i stedet for tall?** Sjekk desimaltegnet og `delimiter`. I en fil som bruker komma mellom kolonnene og punktum i tallene, bruker du `delimiter=","` og fjerner `.replace(",", ".")`.

**I Jupyter eller VS Code** legger du filen i mappen som `Path.cwd()` viser. Bruk samme `filnavn` som i nettleseren. Datafilene følger ikke med når du laster ned notatboken.
:::

::: {.reading-step #measurement-recording title="Hvordan leser jeg et opptak med elapsed_ms?"}
**Er det like lenge mellom målingene?** I formatet Measurement CSV står `elapsed_ms` først. Det er antall millisekunder siden opptaket startet. Komma skiller kolonner og punktum er desimaltegn. Eksemplet har kolonnen `x_cm` for posisjon i centimeter.

Kjør først med tomt filnavn. Hvor langt flyttet vogna seg i løpet av de første 0,15 sekundene? Endre siste tidspunkt til 0,30 s. Hva skjer med det andre tidsintervallet?

```{.pyodide-python}
#| label: guide-python-recording
import numpy as np

opptak = ""
if opptak:
    from ctm_data import recording
    serie = recording(opptak)
    tid = serie.time
    x = serie["x_cm"]
else:
    tid = np.array([0, 0.15, 0.35])
    x = np.array([1.5, 3.5, 5.0])

print("Tid (s):", tid[:3])
print("Posisjon (cm):", x[:3])
print("Intervaller (s):", np.diff(tid)[:2])
```

Har du et slikt opptak? Legg det inn via **Filer** i [det første kodevinduet](#measurement-csv). Gå tilbake hit og skriv filnavnet mellom anførselstegnene i `opptak`. Bytt `x_cm` til navnet på din målekolonne og tilpass enheten i utskriften. `serie.time` gir sekunder, og `np.diff` trekker hvert tidspunkt fra det neste. Leseren i nettleseren beholder de faktiske måletidene.
:::

::: {.reading-step #measurement-selection title="Hvordan velger jeg ut og lagrer målinger?"}
**Hvor mange ganger målte vi vannstanden fra og med 2 s til og med 6 s?** Hver rad gir tid i sekunder og vannstand i centimeter. Tell radene før du kjører koden.

Indeksene starter på 0. I `data[:, 1]` betyr `:` alle radene og `1` den andre kolonnen. En **maske** gir `True` for hver rad vi vil beholde. Her må begge vilkårene på hver side av `&` være oppfylt.

```{.pyodide-python}
#| label: guide-python-select-rows
#| files: true
import numpy as np

utfil = ""
data = np.array([[0, 10.0],
                 [2, 12.5],
                 [5, 13.0],
                 [6, 11.0],
                 [9, 12.0]])
t = data[:, 0]
h = data[:, 1]
print("Første rad:", data[0])
print("Radene med indeks 1 og 2:", data[1:3])

velg = (t >= 2) & (t <= 6)
print(velg)
print("Tid (s):", t[velg])
print("Vannstand (cm):", h[velg])
print("Antall:", len(h[velg]))

if utfil:
    with open(utfil, "x", encoding="utf-8") as fil:
        np.savetxt(fil, data[velg], delimiter=";", fmt="%s",
                   header="tid_s;nivaa_cm", comments="")
```

**Prøv selv.** Bytt `<= 6` med `< 6`. Hvilken måling forsvinner?

**Bruk egne målinger.** [Les CSV-filen](#measurement-csv) med tid i s og vannstand i cm. Fjern så de fem linjene som lager `data` her, fra `data = np.array(` til og med `[9, 12.0]])`. Kjør utvalget med `data` fra filen.

**Lagre utvalget.** Sett `utfil = "utvalg.csv"` og kjør koden. Åpne **Filer**, kryss av for `utvalg.csv` og velg **Last ned fil**. Med `"x"` lager vi en ny fil. Får du `FileExistsError`, velg et nytt navn.

**Vil du lagre flere filer sammen?** Kryss av for originalen og utvalget, eller bruk **Velg alle**. Velg **Last ned ZIP**. Pakk ut `files.zip` på maskinen for å se CSV-filene. Ta en sikkerhetskopi av viktige målinger. Sletter du nettstedsdata, forsvinner også filene i nettleseren.

**Sjekk resultatet.** Kodevinduene deler filer på siden. [Les utvalget](#measurement-csv) med `filnavn = "utvalg.csv"`. Stemmer antall rader med utskriften?

**Mangler siste rad?** Utsnittet `data[1:3]` stopper før indeks 3. Skal du velge etter tid, må du sjekke tidene i første kolonne.
:::

::: {.reading-step #measurement-plot title="Hvordan tegner jeg en graf av målingene?"}
**Har vi målt vannstanden ved 4 s?** Se etter tidspunktet i `t`. Matplotlib tegner en prikk for hvert par av tid og vannstand. Den stiplede linjen binder sammen nabopunktene.

```{.pyodide-python}
#| label: guide-python-plot-level
import matplotlib.pyplot as plt

t = [0, 2, 5, 6, 9]
h = [10, 12.5, 13, 11, 12]

plt.figure(figsize=(5, 3))
plt.plot(t, h, "o", label="Målinger")
plt.plot(t, h, "--", label="Mellom punktene")
plt.xlabel("Tid (s)")
plt.ylabel("Vannstand (cm)")
plt.legend()
plt.tight_layout()
plt.show()
```

**Prøv selv.** Sett `#` foran linjen med `"--"`. Hva kan du fortsatt si om vannstanden mellom 2 og 5 s?

**Ser avstanden mellom alle tidspunktene lik ut?** Med `plt.plot(h)` får du indeksene 0, 1, 2, … på førsteaksen. Bruk `plt.plot(t, h)` for å vise tiden i sekunder.
:::

::: {.reading-step #measurement-series title="Hvordan sammenligner jeg to måleserier?"}
**Viser to målere samme vannstand når pumpen har gått i 4 s?** A måler hvert andre sekund i cm. B måler hvert fjerde sekund i mm. Pumpen starter ved 0 s på klokke A og 30 s på klokke B.

Vi trekker fra 30 s og deler millimeter på 10. Nå kan vi tegne begge seriene i samme koordinatsystem. `[::2]` tar annenhver måling fra A. Sjekk at tidene stemmer før du trekker fra.

```{.pyodide-python}
#| label: guide-python-compare-series
import numpy as np
import matplotlib.pyplot as plt

t_a = np.array([0, 2, 4, 6, 8])
a = np.array([10, 11, 12, 13, 14])
t_b = np.array([30, 34, 38]) - 30
b = np.array([101, 118, 141]) / 10

print("A (s):", t_a[::2], "B (s):", t_b)
print("A − B (cm):", np.round(a[::2] - b, 1))

plt.figure(figsize=(5, 3))
plt.plot(t_a, a, "o", label="A")
plt.plot(t_b, b, "x", label="B")
plt.xlabel("Tid etter pumpestart (s)")
plt.ylabel("Vannstand (cm)")
plt.legend()
plt.tight_layout()
plt.show()
```

**Prøv selv.** Endre `118` til `122`. Hva forteller fortegnet på forskjellen ved 4 s?

**Sammenligner du samme rad?** Andre rad hos A er ved 2 s og hos B ved 4 s. Har du ingen felles tidspunkter, kan du [anslå verdier mellom målingene](#measurement-grid) der tidsintervallene overlapper.
:::

### Undersøk målingene {#measurement-analysis}

::: {.reading-step #measurement-extrema title="Hvordan finner jeg største og minste verdi?"}
**Når var vannstanden høyest og lavest?** Finn tidene for hånd. `np.max` og `np.min` gir vannstandene. `np.argmax` og `np.argmin` gir plassene deres i arrayen. Bruk de samme plassene i `t` for å finne tidene.

```{.pyodide-python}
#| label: guide-python-level-extrema
import numpy as np

t = np.array([0, 2, 5, 6, 9])
h = np.array([10, 12.5, 13, 11, 12])

i = np.argmax(h)
j = np.argmin(h)
print("Indeks for toppen:", i)
print("Høyest:", np.max(h), "cm ved", t[i], "s")
print("Lavest:", np.min(h), "cm ved", t[j], "s")
```

**Prøv selv.** Endre siste vannstand til `13`. Hvilken av de to tidene gir `t[i]`? Ved like verdier finner `argmax` den første.

**Fikk du 2 s for den opprinnelige toppen?** Indeks 2 er den tredje målingen. Les av `t[2]` for å få tiden i sekunder.
:::

::: {.reading-step #measurement-threshold title="Når passerer vannstanden en grense?"}
**Hvor mange grupper av målinger ligger over 12 cm?** Tell først punktene over grensen. Hvor mange grupper danner de?

En gruppe starter når en måling er over grensen og den forrige var på eller under. Når `over` skifter mellom `True` og `False`, skriver vi ut tidene på hver side av passeringen. Vi vet ikke nøyaktig når den skjedde.

```{.pyodide-python}
#| label: guide-python-threshold-groups
import numpy as np

t = np.array([0, 2, 5, 6, 9, 12, 14])
h = np.array([10, 12.5, 13, 11, 12, 14, 11.5])
grense = 12
over = h > grense
print("Tidspunkter (s):", t[over])

grupper = 0
for i in range(len(t)):
    if i > 0 and over[i] != over[i - 1]:
        print("Passering mellom", t[i-1], "og", t[i], "s")
    if over[i]:
        if i == 0 or not over[i-1]:
            grupper += 1
        print("Gruppe", grupper, "ved", t[i], "s")
print("Antall grupper:", grupper)
```

**Prøv selv.** Bytt `>` med `>=` i `over`. Hvilken gruppe får med målingen ved 9 s?

**Fikk du tre grupper med `>`?** Punktene ved 2 og 5 s hører sammen. Starter serien over grensen, teller vi også den første gruppen, selv om vi ikke så vannstanden stige.
:::

::: {.reading-step #measurement-repeats title="Hvor mye varierer gjentatte målinger?"}
**Hvor mye varierer tykkelsen når vi måler den samme platen fem ganger på samme sted?** Hvilket tall ville du sjekket først i måleloggen?

Gjennomsnittet gir en typisk tykkelse. Variasjonsbredden er største minus minste verdi. Standardavviket beskriver spredningen rundt gjennomsnittet. Vi bruker `ddof=1` for et utvalg på minst to målinger. Alle tre størrelsene har enheten mm.

```{.pyodide-python}
#| label: guide-python-repeat-thickness
import numpy as np

d = np.array([2.01, 2.00, 1.99, 2.02, 2.50])
snitt = np.mean(d)
bredde = np.max(d) - np.min(d)
spredning = np.std(d, ddof=1)

print("Snitt:", round(snitt, 3), "mm")
print("Variasjonsbredde:", round(bredde, 3), "mm")
print("Standardavvik:", round(spredning, 3), "mm")
print("Avvik fra snittet (mm):", np.round(d - snitt, 3))
```

**Prøv selv.** Tenk deg at den siste avlesningen var 2,00 mm. Bytt ut `2.50` med `2.00` og sammenlign spredningen. Liten spredning under like forhold tyder på god repeterbarhet.

**Skiller én måling seg ut?** Behold originalen. Sjekk enhet, avlesning og hvor du målte før du eventuelt forkaster en verdi. Selv en måler som viser det samme hver gang, kan vise feil.
:::

### Rutenett og modeller {#measurement-models}

::: {.reading-step #measurement-grid title="Hvordan lager jeg et jevnt rutenett?"}
**Hva kan vannstanden ha vært ved 4 s?** Vi målte 12,5 cm ved 2 s og 13 cm ved 5 s. Hvor på linjestykket mellom punktene ligger anslaget?

`np.linspace` gir ti tidspunkter fra 0 til 9 s, altså ni like lange intervaller. `np.interp` regner ut høyden på linjestykket mellom de to nærmeste målingene på hver side. Det kalles lineær interpolasjon. Tidene i `t` må være strengt stigende.

```{.pyodide-python}
#| label: guide-python-interpolate-level
import numpy as np

t = np.array([0, 2, 5, 6, 9])
h = np.array([10, 12.5, 13, 11, 12])

tid = np.linspace(0, 9, 10)
nivaa = np.interp(tid, t, h, left=np.nan, right=np.nan)
print("Tid (s):", tid)
print("Anslag (cm):", np.round(nivaa, 2))
```

**Prøv selv.** Bytt `(0, 9, 10)` med `(0, 10, 11)`. Hvorfor får du `nan` ved 10 s?

**Ser vannstanden konstant ut etter siste måling?** Uten `left` og `right` gjentar `np.interp` nærmeste endeverdi utenfor måleintervallet. Her markerer vi manglende verdier med `np.nan`. Et anslag utenfor intervallet kalles ekstrapolasjon og krever en antakelse om hva som skjer videre.
:::

::: {.reading-step #measurement-table title="Hvordan lager jeg et fargekart av en måletabell?"}
**Hvor varm er platen ved $x=4$ cm og $y=2$ cm?** Vi måler fra venstre mot høyre langs hver rad, først ved $y=0$, så ved $y=2$ og til slutt ved $y=4$ cm. Finn tallet i den andre raden før du kjører koden.

`reshape` legger de tolv temperaturene i tre rader og fire kolonner. I `T[j, i]` velger `j` raden for `y` og `i` kolonnen for `x`. En hel rad viser en temperaturprofil langs platen.

```{.pyodide-python}
#| label: guide-python-temperature-map
import numpy as np
import matplotlib.pyplot as plt

x = np.array([0, 2, 4, 6])
y = np.array([0, 2, 4])
temperatur = np.array([20, 22, 23, 21,
                       22, 27, 31, 24,
                       21, 24, 26, 22])
T = temperatur.reshape(len(y), len(x))
print("Rader og kolonner:", T.shape)
print("Ved (4, 2) cm:", T[1, 2], "°C")
print("Profil ved y = 2 cm:", T[1, :], "°C")

plt.figure(figsize=(5, 3))
plt.pcolormesh(x, y, T, shading="nearest")
plt.colorbar(label="Temperatur (°C)")
plt.xticks(x)
plt.yticks(y)
plt.xlabel("x (cm)")
plt.ylabel("y (cm)")
plt.axis("equal")
plt.tight_layout()
plt.show()
```

**Prøv selv.** Bytt `T[1, :]` med `T[:, 1]` og endre teksten til `Profil ved x = 2 cm`. Hvor mange tall får du nå?

**Stemmer ikke fargen med avlesningen?** Sjekk rekkefølgen. `T[2, 1]` gir temperaturen ved $x=2$ cm og $y=4$ cm. `reshape` beholder rekkefølgen på tallene, så sjekk også hvilken vei du målte langs hver rad.
:::

::: {.reading-step #measurement-model title="Hvordan sammenligner jeg en modell med målingene?"}
**Stiger vannstanden med en halv centimeter per sekund?** Modellen for vannstanden i cm er $h(t)=10+0{,}5t$ med tid i sekunder. Ved 2 s måler vi 11,2 cm. Ligger modellen for høyt eller for lavt?

Vi regner ut **residualen** $r=\text{målt verdi}-\text{modellverdi}$ ved hvert måletidspunkt. Et punkt over null betyr at modellen gir for lav vannstand. Absoluttverdien $|r|$ gir størrelsen på feilen i cm.

```{.pyodide-python}
#| label: guide-python-model-residuals
import numpy as np
import matplotlib.pyplot as plt

t = np.array([0, 2, 4, 6, 8])
h = np.array([10, 11.2, 11.9, 13.3, 13.8])
modell = 10 + 0.5 * t
r = h - modell
feil = np.abs(r)
print("Residualer (cm):", np.round(r, 2))
print("Absolutte feil (cm):", np.round(feil, 2))
print("Størst:", round(np.max(feil), 2), "cm")
print("Snitt:", round(np.mean(feil), 2), "cm")

plt.figure(figsize=(5, 3))
plt.axhline(0, color="gray")
plt.plot(t, r, "o", label="Målt − modell")
plt.xlabel("Tid (s)")
plt.ylabel("Residual (cm)")
plt.legend()
plt.tight_layout()
plt.show()
```

**Prøv selv.** Endre `0.5` til `0.6`. Hvorfor flytter det siste punktet seg mer enn det første?

**Blir gjennomsnittet nesten null selv om punktene ligger langt fra null?** I `np.mean(r)` kan positive og negative avvik oppheve hverandre. Ta absoluttverdien av hvert avvik før du regner ut gjennomsnittlig absolutt feil.
:::

### Når noe går galt {#measurement-help}

::: {.reading-step #measurement-debugging title="Hvorfor virker ikke Python-koden min?"}
**Hvordan retter jeg én avlesning uten å miste originalen?** Måleloggen viser at den andre vannstanden skulle være 12,5 cm. Hvilke tall venter du å se i originalen etter rettingen?

`np.array` gjør listen om til en tallarray. `dtype=float` gir plass til desimaler. Vi retter en kopi og regner om fra cm til m ved å dele på 100.

```{.pyodide-python}
#| label: guide-python-copy-readings
import numpy as np

liste = [10, 12, 13]
original = np.array(liste, dtype=float)
rettet = original.copy()
rettet[1] = 12.5

print(type(liste), original.shape, original.dtype)
print("Original (cm):", original)
print("Rettet (cm):", rettet)
print("Rettet (m):", rettet / 100)
```

**Prøv selv.** Bytt `original.copy()` med `original` og kjør igjen. Nå viser begge navnene til samme array. Sett tilbake `.copy()` før du bruker egne data.

**Se på siste linje i feilmeldingen.**

- `NameError` ved `np` eller `plt`. Kjør `import numpy as np` eller `import matplotlib.pyplot as plt` i samme vindu.
- `IndexError` ved `original[3]`. Tre verdier har indeks 0, 1 og 2.
- `TypeError` ved `liste / 100`. Gjør listen om til en NumPy-array før du deler.
- `ValueError` når du tegner en graf. Sammenlign `t.shape` og `h.shape` for tid og høyde. Hver høyde må ha ett tidspunkt. Bruk [samme maske](#measurement-selection) på begge.

**Kjører koden, men gir feil tall?** Sjekk `dtype`. I en heltallsarray blir 12,5 til 12 når du setter inn verdien. Er vannstanden hundre ganger for stor, sjekk om du har skrevet m på aksen mens tallene er i cm.
:::
