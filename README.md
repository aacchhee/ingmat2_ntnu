# Matematikk for ingeniørfag 2

Kurset bygges med Quarto og CTM Assessment. Bruk Git, Python 3.12 og
Quarto 1.8.27. Kjør kommandoene fra rotmappen i et virtuelt Python-miljø.

```sh
python -m pip install -r requirements.txt
python scripts/setup.py
```

## Lisens

Med mindre annet er angitt, er originalt materiale i dette prosjektet og
på emnesidene, inkludert tekst, figurer, oppgaver og kode, publisert under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en).
Se [LICENSE](LICENSE) for hele lisensteksten. Tredjepartsmateriale og
avhengigheter beholder sine egne lisenser og krav til kreditering.

Bidragsyterne står i [den felles oversikten](_includes/site/contributors.md).
Listen vises på forsiden av hvert emne.

## Finn riktig fane

Hver fane har én Markdown-fil. Dette gjelder også prøvekapitlene og
Python-veiledningen. Start i `courses/<emnekode>.yml` og følg modulnavnet til
`modules/`. Der finner du kapittelrekkefølgen i `module.yml`.

I kapitlets `.qmd`-fil står innledningen, fanetitlene i riktig rekkefølge og
lenkene til andre kapitler. Under hver fanetittel peker én `include` på
filen du redigerer. Du kan følge stien direkte i GitHub.

```text
_includes/<modul>/<studiested>/<nn>-<kapittel>/<nn>-<fane>.md
```

Hver modul begynner på `01`. Kapittel 4 i Laplace på Gjøvik har
kildefilen [laplace-04-impulse.qmd](modules/laplace/g/laplace-04-impulse.qmd)
og nettadressen `pages/laplace-04-impulse.html` i emnet.
Du finner fanen «Fra hopp til impulser» i
[`04-impulse/03-jumps.md`](_includes/laplace/g/04-impulse/03-jumps.md).
Nummeret `03` betyr at dette er fane 4.3. Rekkefølgen i GitHub
følger dermed rekkefølgen i kapitlet.

| Mappe | Hvem bruker innholdet? | Eksempel |
| --- | --- | --- |
| `all` | Alle studiesteder som bruker modulen | [Fellesmodul · Visualisering](_includes/felles/all/01-surfaces/02-plotting.md) |
| `at` | Ålesund og Trondheim | [PDE · Numerisk transport](_includes/pde/at/03-transport/03-numerical-transport.md) |
| `g` | Gjøvik | [Laplace · Resonans](_includes/laplace/g/06-filters/04-resonance.md) |
| `g2024` | Bare IMAG2024 | [PDE · Ukesoppgave om bølger](_includes/pde/g2024/06-string/05-weekly-problem.md) |

For eksempel bruker [IMAG2023](courses/imag2023.yml) [kapitlet om tilpasning](modules/optimisation/g/optimisation-03-fit.qmd).
Endre oppgavene i [04-basic-python.md](_includes/optimisation/g/03-fit/04-basic-python.md).
En endring i en delt fil gjelder alle emnene som bruker den.

[Python-veiledningen](pages/guide-00-python.qmd) bruker `_includes/site/all/00-python/`.
Felles navigasjon, verktøylinje, nedlasting og bidragsytere ligger i
`_includes/site/`. Skriptet `scripts/overview.py` lager oversikten for
referansebygget fra modulbeskrivelsene.

## Matplotlib i kodevinduene

La studentene se koden som tegner figuren. Start med et spørsmål de kan
undersøke ved å endre én verdi. Her er to eksempler du kan bruke som mal.

- **En kurve.** I [fellesmodulen, fane 1.2](_includes/felles/all/01-surfaces/02-plotting.md#fra-punkter-til-en-kurve)
  tegner studentene en parabel med fire punkter. Hvorfor blir det tre rette
  linjestykker? La dem bytte fra 4 til 40 punkter i `np.linspace` og kjøre
  på nytt. Til den første kurven holder det med `plt.plot(x, y)` og `plt.show()`.
- **En animasjon.** I [IMAG2024, PDE, fane 4.2](_includes/pde/g2024/04-rod/02-hot-spot.md)
  følger studentene temperaturen i en stav. Først regner de ut temperaturene.
  Så oppdaterer `vis(j)` den samme kurven for hvert tidspunkt. Faste aksegrenser
  gjør det lett å se at toppen synker. Ta med hele avslutningen fra
  `ani = FuncAnimation(...)` når du kopierer eksemplet. Den viser filmen
  både i nettleseren og i en Jupyter-notatbok.

Legg koden i et `pyodide-python`-vindu i fanens Markdown-fil. Gi en ny kopi
en egen, stabil `#| label:`. Ta med importene i vinduet, og prøv eksemplet
fra en nyåpnet fane. Last også ned notatboken og kjør den fra starten.
Kontroller eksemplene over med `python scripts/check-common-figures.py`
og `python scripts/check-gjovik.py`.

## Interaktive figurer med JavaScript

Hold kapitlene i Quarto og Markdown. Legg hver interaktive figur i en egen
fil i samme mappe som fanen og JavaScript-koden i `figures/`. Dette gjelder
også eventuelle JSXGraph-figurer. I kapitlet trenger du bare én linje,
for eksempel

```markdown
{{< include /_includes/optimisation/g/05-constraints/road.html >}}
```

Bruk vanlige bildelenker med alternativ tekst for SVG-tegninger.
Stien starter i prosjektroten, så den fungerer også i de enkelte emnebyggene.

Figurene i `figures/` kjøres lokalt i nettleseren uten ekstra pakker.
Skyveknappene kan styres med piltastene. Romfigurene kan dreies ved å dra
i dem eller bruke knappene. Avlesningen i tekst oppdateres samtidig.
I Jupyter-notatboken kan du bruke de tilhørende Python-eksemplene.

Ideen om å utforske samme flate fra flere vinkler er inspirert av
[CalcPlot3D](https://sites.monroecc.edu/multivariablecalculus/) av Paul Seeburger
og prosjektets [læringsaktiviteter](https://sites.monroecc.edu/multivariablecalculus/3d-learning-activities/).
Se også [eksemplene om differensialligninger](https://sites.monroecc.edu/multivariablecalculus/visualizing-differential-equations/).
Vi har laget figurene her fra grunnen av med ligningene i kapitlene.
De eksterne ressursene har [egne bruksvilkår](https://sites.monroecc.edu/multivariablecalculus/terms-of-use/).

Kjør `node scripts/test-figures.mjs` med Node 22.12 eller nyere for å
kontrollere snittene, tangentene og signalene.

## Bygg emnesidene

Etter `python scripts/setup.py` kan du bygge alle emner eller velge emnekoder.
Kjør fra prosjektmappen. Det er bare nødvendig å installere tilleggene én gang
for alle emnene.

```sh
python scripts/test_courses.py
python scripts/build_courses.py --jobs 2
python -m http.server 8000 --directory site
```

Åpne [emneoversikten](http://localhost:8000/). For å arbeide med to emner
kan du kjøre `python scripts/build_courses.py imag2024 imat2022`.
Oversikten viser da de to emnene. Kjør uten emnekoder for å bygge hele
oversikten på nytt. Bruk `python scripts/build_courses.py --check` for å
kontrollere en eksisterende full bygging.

Hvert emne har sin egen mappe, for eksempel `site/imag2024/`. Quarto bygger
bare de valgte kapitlene i et midlertidig prosjekt. Hvert emne får egen
søkefil, innholdsfortegnelse, oversikt og nøkkel for lagrede svar.

Et kodevindu og en oppgave på samme side må ha ulike verdier for `#| label:`.
For nye kodevinduer kan du bruke modul, studiested, kapittel og tema,
for eksempel `pde-at-transport-characteristics`.
Bruk samme etikett når et kapittel deles mellom emner. Emnekoden og siden
skiller de lagrede svarene. Bygget stopper hvis en etikett brukes to ganger
på samme side eller lagring blir slått av. Gi også funksjonene i oppgavene
egne navn slik at eksemplene ikke overskriver dem i Jupyter.

`python scripts/check-student-answers.py` prøver startkoden, fasitsvaret
og et galt svar for hver oppgave. Legg til flere gyldige svar og typiske
regnefeil når du endrer hva en oppgave skal godta.
GitHub Actions lagrer hele `site/` som artefakten `courses`. En lokal
webserver kan bruke denne mappen direkte.

### Velg moduler

Filnavnet under `courses/` er emnekoden med små bokstaver. Emnekoden avgjør
studiestedet. Python i nettleseren følger alltid med. I `courses/imag2024.yml`
står modulene i den rekkefølgen studentene møter dem.

```yaml
modules:
  - felles
  - pde/g2024
  - discrete/g
```

| Emne | Etter fellesmodulen |
| --- | --- |
| 2012 | Laplacetransformasjon og fourieranalyse |
| 2022 | Partielle differensialligninger og fourieranalyse |
| 2023 | Partielle differensialligninger og optimering |
| 2024 | Partielle differensialligninger og diskret matematikk |

For moduler med campusvarianter deler Ålesund og Trondheim `at`. Gjøvik
bruker `g`. IMAG2024 har en egen PDE-modul i `modules/pde/g2024/`.
Hver av de seks ukene har en innledning, fire fagfaner og en ukesoppgave
med et eget kodevindu. **Basic python** har fem vurderte oppgaver og én
feilsøkingsoppgave per uke. Endringer her påvirker bare IMAG2024. Bygg den med
`python scripts/build_courses.py imag2024`.

### Endre innhold og oversikt

1. Finn modulens `module.yml`. Listen `chapters` gir rekkefølgen.
   Bruk korte navn som `grid` i listen. Står `grid` på andre plass i PDE,
   heter kapitlet `pde-02-grid.qmd` og mappen med fanene `02-grid/`.
   Flytter du et kapittel, må du også oppdatere filnavn, mapper, titler og lenker.
2. Legg nye kapitler i samme mappe som modulfilen. De eksisterende
   kapitlene viser hvordan du legger én `include` under hver fanetittel.
   Gi fanene nummer fra `01` i hvert kapittel, også i prøvekapitler og
   Python-veiledningen. Flytter du en fane, oppdaterer du filnavn, `include` og
   nummeret i fanetittelen. Behold lenkemålet, for eksempel `#hopp`.
   `python scripts/test_courses.py` sjekker at numrene følger rekkefølgen.
3. Skriv et spørsmål og et sammendrag under den samme nøkkelen i `overview`.
   Alle kursoversiktene henter teksten herfra. Byggingen stopper hvis
   beskrivelsen mangler.
4. `draft: true` merker prøveinnhold. Hvert prøvekapittel har tre fagfaner
   og én oppgave i **Basic python**. Fjern merket når modulen er ferdig og
   kapitlene har de fem ordinære oppgavene.
5. Bruk **Se også** for valgfrie lenker mellom kapitler. En slik lenke
   utelates hvis målkapittelet mangler. Vanlige lenker må virke i alle
   emnene som bruker siden.

### Fourieranalyse på alle tre studiesteder

Alle seks emnene med nummer 2012 eller 2022 deler kapitlene og beskrivelsene i
`modules/fourier/`. Hvert av de fem ukekapitlene samler to forelesninger fra Ålesund.
Bygg alle seks med
`python scripts/build_courses.py imaa2012 imat2012 imag2012 imaa2022 imat2022 imag2022`.
Kjør `python scripts/check-fourier.py` med NumPy og Matplotlib for å kontrollere
beregningene og figurene. Lydforsøket lager tonene i nettleseren.

### Laplacetransformasjon på Gjøvik

IMAG2012 bruker de seks kapitlene i `modules/laplace/g/`.
Rediger tekst, kodevinduer og oppgaver i fanefilene under `_includes/laplace/g/` og
oppdater beskrivelsen i `module.yml` når innholdet endres. Hvert kodevindu
kan kjøres for seg. Bygg emnet med `python scripts/build_courses.py imag2012`.
Kjør `python scripts/check-laplace.py` med NumPy, Matplotlib, SciPy og
SymPy installert for å kontrollere eksemplene direkte fra kildene.

### Optimering på Gjøvik

IMAG2023 henter sju kapitler fra `modules/optimisation/g/`. Studentene
undersøker ett eksempel for hånd, prøver det i et kodevindu og tolker
resultatet. De fem oppgavene i **Basic python** trener på små deler av
beregningen. Bygg med `python scripts/build_courses.py imag2023`.

Regneeksemplene kan følges for hånd. Koden som tegner figurene med Matplotlib,
er synlig fra starten. Referansefigurene ligger sammen
med fanefilene i `_includes/optimisation/g/` som WebP-filer. Tegneprogrammene kan kjøres uavhengig av
de korte eksemplene.
Etter endringer i tegnekoden lager du figurene på nytt med
`python scripts/check-gjovik.py --figures`. Uten `--figures` kontrollerer
skriptet regneeksemplene i optimering og PDE for IMAG2024 uten å skrive
filer. Begge deler krever NumPy, Matplotlib og SciPy.

### Felles referansebygg


`quarto render` i rotmappen bygger Python, fellesmodulen og hele PDE-modulen
for de numeriske kontrollene. Kjør `python scripts/check-course.py` etterpå.
Bruk `quarto preview` for å arbeide lokalt med disse kapitlene.

`quarto-extensions.yml` velger én versjon av CTM Assessment. Pakken
velger notebook, biblioteker og øvrige tillegg. Kjør oppsettet på nytt
når versjonen endres. Se de installerte versjonene i
`.private-extensions/resolved-repos.json`. Hold de genererte mappene utenfor Git.

Referansesidene i `pages/` henter kapitlene fra `modules/felles/` og
`modules/pde/at/`. De bruker samme filnavn som kapitlene i emnebyggene.
Python-veiledningen har nummer `00` og brukes i alle emner.

Kjør kodevinduene ovenfra og ned i hver fane. Prøv også en endring
uten å kjøre cellen. Velg **Last ned som Jupyter-notatbok (.ipynb)** og
sjekk at den nye koden er med. Bruk Jupyter med NumPy og Matplotlib
for å kjøre notatboken fra starten. I de enkelte emnene kan du også trenge
SciPy og SymPy. Se [veiledningen om eksport](pages/guide-00-python.qmd).

GitHub Actions bygger og kontrollerer endringsforslag. Bare en oppdatering
av `main` publiserer det kontrollerte nettstedet på GitHub Pages.
[Emneoversikten](https://aacchhee.github.io/ingmat2_ntnu/previews/courses/)
samler alle tolv emnene.
[Forsiden](https://aacchhee.github.io/ingmat2_ntnu/) viser referanseversjonen
med fellesmodulen og PDE.

### Navigasjon

Bruk én `.panel-tabset` per side. Gi nye PDE-faner stabile mål som
`## 7.3 Matrise og randverdier {#pde-10-3}`. Bruk vanlige underoverskrifter
og korte lenker i `.lesson-jumps` inne i lange faner. Forrige og neste
fane hentes fra overskriftene. Legg lenker til beslektede temaer i
`.lesson-related` etter fanene, for eksempel
`[Kroneckerprodukt](pde-07-poisson2d.qmd#pde-10-3)`.

Du kan starte i hvilken som helst fane. Kodevinduene på en side bruker
samme Python-miljø. Ved fanebytte eller omstart kjører du vinduene i den
valgte fanen fra toppen. Endringer i en annen fane overføres ikke til
startkoden her.

Legg felles beregninger mellom `# begin: navn` og `# end` i et kodevindu.
Skriv `# reuse: navn` i senere kodevinduer som trenger egne kopier.
`scripts/tab-examples.lua` setter inn koden ved rendering. Studentene
ser den i kodevinduet og får den med i Jupyter. Hold figurer, animasjoner
og kode som ber om inndata utenfor slike utdrag.

Etter rendering sjekker `python scripts/check-course.py` lenkene og
fanene. `python scripts/check-examples.py` kjører de ferdige eksemplene
med tomt navnerom for hver fane og tester utvalgte numeriske resultater.
Til den siste kontrollen trenger du NumPy og Matplotlib
(`python -m pip install numpy matplotlib`). De fagspesifikke kontrollene
sammenligner blant annet plott, randverdier og numeriske løsninger med
kjente resultater. Kjør alle kontrollene etter rendering med

```sh
for check in scripts/check-*.py; do python "$check" || exit 1; done
```

### Basic python

Hvert kapittel avsluttes med fanen **Basic python** (`#basicpython`).
Filnavnet følger plasseringen i kapitlet. Er dette den femte fanen,
heter filen `05-basic-python.md`. Oppgavene bruker
`py-exercise` og deler ingen variabler med kodeeksemplene. I et ferdig
kapittel er det fem oppgaver. Alle fem har et ferdig funksjonshode. I de tre første
erstatter studenten `pass` med sin egen kode. I fellesmodulen sperrer
`py-exercise.forbidden-imports` import av SymPy på sidenivå.
Regelen gjelder ikke kodevinduene i teorien eller oppgavene i PDE-modulen.
De to siste har kjørbar startkode som skal endres. Vis eventuelle
førverdier i oppgaveteksten. **Sjekk** vurderer svaret med en gang.

`py-exercise.feedback` i `_quarto.yml` gir alle fem oppgavene en knapp for
KI-tilbakemelding. Behold `#| task:` og legg den matematiske beskrivelsen
rett før kodeblokken under samme overskrift. Dette gjelder også feilsøkingen.

`feedback/basic-python.yml` beskriver fire nivåer av hjelp. Alle
`py-exercise`-oppgaver bruker denne innstillingen. Bare kodevinduet for
feilsøking får `#| feedback-policy: basic-python`. De andre eksemplene
bruker standardinnstillingene i CTM. `reset-on-run: false` lar studenten
prøve koden mellom hintene. Etter nivå fire gjentas samme nivå. På alle
nivåer skal KI la studenten finne svaret og skrive rettingen selv.

Behold `{#basicpython quiz=basic-python}` på faneoverskriften.
CTM Assessment beregner poengsummen for de fem oppgavene og viser
delpoeng. `_includes/site/navigation.html` flytter de samme fem knappene inn
i fanen på både små og store skjermer. Ingen egen poengsum lagres.

Hvert ferdige PDE-kapittel har også en sjette oppgave om feilsøking. Den bruker
et vanlig kodevindu med en lokal funksjon, uten automatisk vurdering.
Merk den tilsiktede feilen tydelig i oppgaveteksten og i kodekommentaren.
Studentene kan be om KI-tilbakemelding fra kodevinduet. Hold statiske
hint og rettingen utenfor studentens side. `scripts/check_debugging.py`
kontrollerer både feilen og rettingen når du kjører `scripts/check-examples.py`.

Behold oppgavenes etiketter når du redigerer, slik at studentene finner
igjen lagrede svar. Ta med en modelløsning etter `## RIGHT ##` og en
vanlig feil etter `## WRONG ##`. Quarto kontrollerer dem under rendering.

Nummereringen starter på 1 i hver modul. Behold eksisterende mål som
`#pde-10-3` selv om nummeret på fanen endres. Da virker gamle lenker.
