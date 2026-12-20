# Matematikk for ingeniørfag 2

På [forsiden](https://aacchhee.github.io/ingmat2_ntnu/) velger du studiested
og emnekode. Hvert av de tolv emnene har sin egen adresse, for eksempel
[IMAG2012](https://aacchhee.github.io/ingmat2_ntnu/imag2012/).

## Rediger på GitHub

Du kan rette tekst, eksempler og oppgaver i nettleseren uten å installere noe.

1. Velg grenen [`dev`](https://github.com/aacchhee/ingmat2_ntnu/tree/dev).
   [Finn fanen](#finn-riktig-fane) og sjekk hvilke emner som bruker filen.
2. Åpne Markdown-filen, velg blyanten og gjør endringen. Har du skrivetilgang,
   lagrer du direkte i `dev` med **Commit changes**. Ellers kan du foreslå
   endringen i en pull request til `dev`.
3. Vent til **Build and publish** er ferdig under **Actions**. Se resultatet i
   [forhåndsvisningen](https://aacchhee.github.io/ingmat2_ntnu/previews/courses/).
   Alle som arbeider i `dev`, deler denne versjonen. Den er offentlig og har
   egne lagrede svar. Hvis byggingen feiler, vises siste vellykkede versjon.
4. Når innholdet er klart, velger du **Pull requests → New pull request**
   med **base: main** og **compare: dev**. Se over alle endringene under
   **Files changed**. Forslaget tar med alt som ligger i `dev` siden sist.
5. Kontroller at testene er bestått før dere slår sammen grenene.
   Når byggingen på `main` er ferdig, er endringene publisert på forsiden.
   Behold `dev` til neste runde.

Se [Bygg emnesidene lokalt](#bygg-emnesidene-lokalt) for oppsett og
kontroller på egen maskin.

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

## Velg moduler

Filnavnet under `courses/` er emnekoden med små bokstaver. Emnekoden avgjør
studiestedet. Python i nettleseren følger alltid med. I `courses/imag2024.yml`
står modulene i den rekkefølgen studentene møter dem.

```yaml
modules:
  - felles
  - pde/g2024
  - discrete/g
```

| Emne | Etter fellesmodulen | Prøveinnhold |
| --- | --- | --- |
| 2012 | Laplacetransformasjon og fourieranalyse | Laplace i Ålesund og Trondheim |
| 2022 | Partielle differensialligninger og fourieranalyse | PDE på Gjøvik |
| 2023 | Partielle differensialligninger og optimering | PDE på Gjøvik, optimering i Ålesund og Trondheim |
| 2024 | Partielle differensialligninger og diskret matematikk | Diskret matematikk på alle studiesteder |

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
   For `felles` og `pde/at` må du i tillegg oppdatere filene og henvisningene
   i `pages/` og rekkefølgen i sidemenyen i `_quarto.yml`.
2. Legg nye kapitler i samme mappe som modulfilen. De eksisterende
   kapitlene viser hvordan du legger én `include` under hver fanetittel.
   Gi fanene nummer fra `01` i hvert kapittel, også i prøvekapitler og
   Python-veiledningen. Flytter du en fane, oppdaterer du filnavn og `include`.
   Oppdater også nummeret i fanetittelen i fagkapitlene. Python-veiledningen
   har bare nummer i filnavnene. Behold lenkemålet, for eksempel `#hopp`.
   `python scripts/test_courses.py` sjekker at numrene følger rekkefølgen.
3. Skriv et spørsmål og et sammendrag under den samme nøkkelen i `overview`.
   Alle kursoversiktene henter teksten herfra. Byggingen stopper hvis
   beskrivelsen mangler.
4. `draft: true` merker prøveinnhold. Hvert prøvekapittel har tre fagfaner
   og én oppgave i **Basic python**. Fjern merket når modulen er ferdig og
   kapitlene har de fem ordinære oppgavene. Oppdater da også kolonnen
   «Prøveinnhold» i tabellen over.
5. Bruk **Se også** for valgfrie lenker mellom kapitler. En slik lenke
   utelates hvis målkapittelet mangler. Vanlige lenker må virke i alle
   emnene som bruker siden.

## Navigasjon og kodevinduer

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
Skriv `# reuse: navn` i senere kodevinduer på samme side som trenger egne kopier.
`scripts/tab-examples.lua` setter inn koden ved rendering. Studentene
ser den i kodevinduet og får den med i Jupyter. Hold figurer, animasjoner
og kode som ber om inndata utenfor slike utdrag.

Gi hvert kodevindu og hver oppgave sin egen verdi for `#| label:`.
For nye kodevinduer kan du bruke modul, studiested, kapittel og tema,
for eksempel `pde-at-transport-characteristics`.
Bruk samme etikett når et kapittel deles mellom emner. Emnekoden og siden
skiller de lagrede svarene. Bygget stopper hvis en etikett brukes to ganger
på samme side eller lagring blir slått av. I referansebygget sjekker
`scripts/check-course.py` også at etikettene er unike på tvers av sidene.
Gi funksjonene i oppgavene egne navn slik at eksemplene ikke overskriver
dem i Jupyter.

Legger du til eller fjerner et kodevindu, må du sjekke om kontrollene
teller vinduene. Se for eksempel `scripts/check-examples.py`,
`scripts/check-gjovik.py` og `scripts/check-laplace.py`. Oppdater forventet
antall og legg til en kontroll av resultatet i det nye eksemplet.

## Basic python

Hvert fagkapittel slutter med en fane for **Basic python**. Hvis den er
fane nummer fem, heter filen `05-basic-python.md`. Behold
`{#basicpython quiz=basic-python}` i fanetittelen. Da viser CTM Assessment
framdrift og delpoeng. Studenten kan trykke på et nummer for å gå til oppgaven.

Et ferdig kapittel har fem vurderte oppgaver. Et prøvekapittel har én.
Bruk `py-exercise`. Hver oppgave kjøres for seg og har et ferdig funksjonshode.
I de tre første oppgavene erstatter studenten `pass` med egen kode.
I de to siste endrer studenten et program som allerede kan kjøres.
Forklar hva studenten skal endre og hva funksjonen skal returnere.

I fellesmodulen sperrer `py-exercise.forbidden-imports` import av SymPy
i de vurderte oppgavene. Studentene kan fortsatt bruke SymPy i kodevinduene.

### Kodeblokker med punktum

Skriv åpningen med punktum: ` ```{.py-exercise} ` for en vurdert oppgave og
` ```{.pyodide-python} ` for et kodevindu. Alle Quarto-versjoner leser denne
formen som en vanlig kodeblokk. Den eldre formen uten punktum,
` ```{py-exercise} ` og ` ```{pyodide-python} `, gir samme oppgave og samme
vindu, med samme merkelapp, lagrede svar og notatbok. En side kan blande
formene.

Kontrollskriptene leser blokkene med [`scripts/fences.py`](scripts/fences.py),
så de godtar begge formene. `python scripts/fences.py` teller blokkene av hver
form, og `python scripts/fences.py --migrate` skriver om de eldre åpningene.
Bare åpningslinjen endres. `python scripts/check-fences.py` kontrollerer at
eldre form, punktumform og en blanding gir samme blokker og samme oppsett med
`# reuse:`. Etter `quarto render` kontrollerer den også at den installerte
`pyodide-interaktiv` leser formene som kapitlene bruker.

Behold oppgavens etikett når du redigerer. Legg testene etter `## TESTS ##`,
en modelløsning etter `## RIGHT ##` og en vanlig feil etter `## WRONG ##`.
Quarto kontrollerer svarene under byggingen. Med
`python scripts/check-student-answers.py` kan du også kontrollere startkoden
og alternative studentsvar. Legg gjerne til flere riktige løsninger og typiske
regnefeil i skriptet.

### Feilsøking

I hvert ferdige kapittel i PDE, fourieranalyse, Laplace på Gjøvik og optimering
på Gjøvik får studentene også en sjette oppgave. De retter en feil i et vanlig
kodevindu uten automatisk vurdering. Opplys om feilen i oppgaveteksten og i en
kodekommentar. La studenten finne rettingen. Hold statiske hint og løsningen
utenfor studentens side.

Feilen skal ligge i metoden fra kapitlet, ikke i en skrivefeil. Programmet
kjører uten feilmelding, men skriver ut et resultat som avviker fra det
oppgaveteksten sier at vi skal få. Rettingen er én endring i én linje.
Kontrollen sjekker at feilen står i koden nøyaktig én gang, og at utskriften
først blir riktig etter rettingen.

| Kapitler | Slik kontrollerer du feilen og rettingen |
| --- | --- |
| PDE i Ålesund og Trondheim | Kjør `quarto render` og deretter `python scripts/check-examples.py`. |
| PDE i IMAG2024 og optimering på Gjøvik | Kjør `python scripts/check-gjovik.py` direkte på kildefilene. |
| Fourieranalyse | Kjør `python scripts/check-fourier.py` direkte på kildefilene. |
| Laplace på Gjøvik | Kjør `python scripts/check-laplace.py` direkte på kildefilene. |

### KI-tilbakemelding

`py-exercise.feedback` i [`_quarto.yml`](_quarto.yml) gir de vurderte oppgavene
en knapp for KI-tilbakemelding. Behold `#| task:` og legg den matematiske
beskrivelsen rett før kodeblokken under samme overskrift. Det gjelder også
feilsøking og ukesoppgaver.

[`feedback/basic-python.yml`](feedback/basic-python.yml) beskriver fire nivåer
av hjelp. Alle `py-exercise`-oppgaver bruker disse nivåene. I kodevinduene
for feilsøking og i de seks ukesoppgavene i PDE for IMAG2024 velger du
samme opplegg med `#| feedback-policy: basic-python`. De gjennomgåtte
eksemplene bruker standardinnstillingene i CTM.

`reset-on-run: false` lar studenten prøve koden mellom hintene. Etter nivå
fire gjentas samme nivå. På alle nivåer ber vi KI om å veilede studenten
uten å gi fasiten eller den rettede koden.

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

Legg koden i et ` ```{.pyodide-python} `-vindu i fanens Markdown-fil. Gi en ny kopi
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

Visningen av en flate og et snitt side om side er inspirert av Paul Seeburgers CalcPlot3D.

Kjør `node scripts/test-figures.mjs` med Node 22.12 eller nyere for å
kontrollere snittene, tangentene og signalene.

## Bygg emnesidene lokalt

Bruk Git, Python 3.12 og Quarto 1.8.27. Kjør kommandoene fra rotmappen
i et virtuelt Python-miljø. Installer tilleggene én gang for alle emnene.
NumPy, Matplotlib og SciPy trengs for de matematiske kontrollene.

```sh
python -m pip install -r requirements.txt
python -m pip install numpy matplotlib scipy
python scripts/setup.py
```

`quarto-extensions.yml` velger én versjon av CTM Assessment. Pakken
velger notebook, biblioteker og øvrige tillegg. Kjør oppsettet på nytt
når versjonen endres. Se de installerte versjonene i
`.private-extensions/resolved-repos.json`. Hold de genererte mappene utenfor Git.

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

GitHub Actions lagrer hele `site/` som artefakten `courses`. En lokal
webserver kan bruke denne mappen direkte.

Kjør `python scripts/build_courses.py --preview` for å bygge samme versjon
som på `dev`. Den bruker også `site/`. Kjør uten `--preview` for å bygge
den ordinære emneoversikten igjen.

### Felles referansebygg

`quarto render` i rotmappen bygger Python-veiledningen, fellesmodulen
og PDE for Ålesund og Trondheim i `_site/`. Dette er referansebygget
for de matematiske kontrollene. GitHub Pages bruker emnene i `site/`.
Bruk `quarto preview` for å arbeide lokalt med disse kapitlene.

Referansesidene i `pages/` henter kapitlene fra `modules/felles/` og
`modules/pde/at/`. De bruker samme filnavn som kapitlene i emnebyggene.
Python-veiledningen har nummer `00` og brukes i alle emner.

Kjør kodevinduene ovenfra og ned i hver fane. Prøv også en endring
uten å kjøre cellen. Velg **Last ned som Jupyter-notatbok (.ipynb)** og
sjekk at den nye koden er med. Bruk Jupyter med NumPy og Matplotlib
for å kjøre notatboken fra starten. I de enkelte emnene kan du også trenge
SciPy og SymPy. Se [veiledningen om eksport](pages/guide-00-python.qmd).

Etter rendering sjekker `python scripts/check-course.py` lenkene og
fanene. `python scripts/check-examples.py` kjører de ferdige eksemplene
med tomt navnerom for hver fane og tester utvalgte numeriske resultater.
De fagspesifikke kontrollene sammenligner plott, randverdier og løsninger med
kjente resultater. Kjør alle kontrollene etter rendering med

```sh
for check in scripts/check-*.py; do python "$check" || exit 1; done
```

### Fourieranalyse på alle tre studiesteder

Alle seks emnene med nummer 2012 eller 2022 deler kapitlene og beskrivelsene i
`modules/fourier/`. Hvert av de fem ukekapitlene samler to forelesninger fra Ålesund.
Bygg alle seks med
`python scripts/build_courses.py imaa2012 imat2012 imag2012 imaa2022 imat2022 imag2022`.
Kjør `python scripts/check-fourier.py` med NumPy og Matplotlib for å kontrollere
beregningene, figurene og feilsøkingsoppgavene. Lydforsøket lager tonene i nettleseren.

### Laplacetransformasjon på Gjøvik

IMAG2012 bruker de seks kapitlene i `modules/laplace/g/`.
Rediger tekst, kodevinduer og oppgaver i fanefilene under `_includes/laplace/g/` og
oppdater beskrivelsen i `module.yml` når innholdet endres. Hvert kodevindu
kan kjøres for seg. Bygg emnet med `python scripts/build_courses.py imag2012`.
Kjør `python scripts/check-laplace.py` med NumPy, Matplotlib, SciPy og
SymPy installert for å kontrollere eksemplene og feilsøkingsoppgavene direkte
fra kildene.

### Optimering på Gjøvik

IMAG2023 henter sju kapitler fra `modules/optimisation/g/`. Studentene
undersøker ett eksempel for hånd, prøver det i et kodevindu og tolker
resultatet. De fem oppgavene i **Basic python** trener på små deler av
beregningen. I den sjette oppgaven finner og retter studentene en feil i
metoden. Bygg med `python scripts/build_courses.py imag2023`.

Regneeksemplene kan følges for hånd. Koden som tegner figurene med Matplotlib,
er synlig fra starten. Referansefigurene ligger sammen
med fanefilene i `_includes/optimisation/g/` som WebP-filer. Tegneprogrammene kan kjøres uavhengig av
de korte eksemplene.
Etter endringer i tegnekoden lager du figurene på nytt med
`python scripts/check-gjovik.py --figures`. Uten `--figures` kontrollerer
skriptet regneeksemplene og feilsøkingsoppgavene i optimering for IMAG2023 og
PDE for IMAG2024 uten å skrive filer. Begge deler krever NumPy, Matplotlib og SciPy.

## Lisens

Med mindre annet er angitt, er originalt materiale i dette prosjektet og
på emnesidene, inkludert tekst, figurer, oppgaver og kode, publisert under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en).
Se [LICENSE](LICENSE) for hele lisensteksten. Tredjepartsmateriale og
avhengigheter beholder sine egne lisenser og krav til kreditering.

Bidragsyterne står i [den felles oversikten](_includes/site/contributors.md).
Listen vises på forsiden av hvert emne.
