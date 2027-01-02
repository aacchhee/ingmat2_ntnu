# Matematikk for ingeniørfag 2

Se [veiledningen for bidragsytere](AGENTS.md) for kursdesign, språk og Python-oppgaver.

På [forsiden](https://aacchhee.github.io/ingmat2_ntnu/) velger du studiested
og emnekode. Hvert av de tolv emnene har sin egen adresse, for eksempel
[IMAG2012](https://aacchhee.github.io/ingmat2_ntnu/imag2012/).

## Slik arbeider du

1. **Finn filen.** Kapitlet `pages/laplace-04-impulse.html` i IMAG2012 har kilden
   `modules/laplace/g/laplace-04-impulse.qmd`. Modulene til emnet står i
   `courses/imag2012.yml`. Fanene ligger i
   `_includes/laplace/g/04-impulse/`, én Markdown-fil per fane. En modul der
   `module.yml` bare har `chapters-from`, for eksempel `chapters-from: fourier/at`,
   henter kapitlene og beskrivelsene fra den modulen, bortsett fra kapitlene som
   har en egen kapittelfil med samme navn i mappen.
2. **Rediger Markdown.** På GitHub bruker du blyanten i grenen `dev`. Lokalt
   bruker du en vanlig editor.
3. **Sett opp maskinen én gang** (se [Bygg emnesidene lokalt](#bygg-emnesidene-lokalt)):
   lag et virtuelt Python-miljø, kjør `python -m pip install -r requirements.txt`
   og så `python scripts/setup.py`.
4. **Forhåndsvis ett kapittel** fra det aktiverte miljøet:
   `quarto preview modules/<fag>/<sted>/<kapittel>.qmd`, for eksempel
   `modules/laplace/g/laplace-04-impulse.qmd` eller
   `modules/felles/at/felles-01-surfaces.qmd`. Første gang bygger
   `quarto preview` alle kapitlene (noen minutter), og den stopper hvis ett av
   dem feiler. Etterpå tar et kapittel omtrent ti sekunder. `quarto render` med
   samme fil bygger bare ditt kapittel, på omtrent ti sekunder. Har du endret en
   fanefil under `_includes`, lagrer du kapitlets `.qmd`-fil på nytt og laster
   siden på nytt. Quarto stopper med en melding hvis en etikett er brukt to
   ganger, et oppgavevalg er ukjent eller `## RIGHT ##`/`## WRONG ##` ikke
   stemmer med testene.
5. **Bare Python?** `python scripts/check-examples.py _includes/<fag>/<sted>/<nn-kapittel>`,
   for eksempel `_includes/laplace/g/04-impulse`, kjører kodevinduene i kapitlet
   på noen sekunder uten å bygge sidene. Kapitlets `.qmd`-fil virker også.
6. **Lagre i `dev`.** GitHub Actions kjører [kontrollene](#hva-kontrollene-sjekker)
   og bygger alle tolv emnene. Etter omtrent ti minutter er
   [forhåndsvisningen](https://aacchhee.github.io/ingmat2_ntnu/previews/courses/)
   oppdatert. Blir byggingen rød, står fil, etikett eller lenke og hva som er galt,
   i det røde steget.
7. **Publiser** med en pull request fra `dev` til `main`.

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
5. Kontroller at [kontrollene](#hva-kontrollene-sjekker) er grønne før dere
   slår sammen grenene. Når byggingen på `main` er ferdig, er endringene
   publisert på forsiden. Behold `dev` til neste runde.

Se [Bygg emnesidene lokalt](#bygg-emnesidene-lokalt) for oppsett og
kontroller på egen maskin.

## Hva kontrollene sjekker

Kontrollene beskytter studentene. GitHub Actions kjører dem for hver endring
og stopper med en melding som nevner fil og linje eller etikett. Du kan også
kjøre dem selv (se [Forhåndsvis kapitlene](#forhåndsvis-kapitlene)).

- **Hvert kodevindu kjører.** Vinduene i hver fane kjøres ovenfra og ned,
  slik en student gjør. Skal et vindu vise en feil, skriver du linjen
  `# forventet feil` i vinduet.
- **Oppgavene stemmer.** Når siden bygges, også i `quarto preview`, kjøres
  modelløsningen etter `## RIGHT ##` og hver vanlig feil etter `## WRONG ##`
  mot testene.
- **Etikettene.** Hvert kodevindu har en `#| label:`, og ingen etikett er brukt
  to ganger på samme side. Se [hva som skjer med lagrede svar](#lagrede-svar-ved-redigering).
- **Fanenumrene.** En fanetittel i et fagkapittel begynner med kapittel- og
  fanenummer, for eksempel `## 4.3 Fra hopp til impulser`. En `##`-overskrift
  i en fanefil blir en ekstra fane uten nummer, så kontrollen melder fra om den.
- **Filer og lenker.** Filene og figurene et kapittel viser, finnes og ligger i
  kapitlets egen fanemappe eller i `_includes/site/`, og Quarto kan lese hver
  `include`-linje. Hver fanefil i en fanemappe vises i et kapittel. Lenkene på
  de ferdige sidene virker.

GitHub Actions kjører alle `scripts/check-*.py` og bygger deretter alle tolv
emnene. Byggingen sjekker også lagringen, lenkene og at eksemplene ikke
overskriver oppgavefunksjonene i Jupyter-notatboken.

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
Nummeret `03` viser at dette er fane 4.3. Det er rekkefølgen i kapitlets
`.qmd`-fil som gjelder.

| Mappe | Hvem bruker innholdet? | Eksempel |
| --- | --- | --- |
| `at` | Ålesund og Trondheim (IMAA og IMAT). I fourieranalyse også Gjøvik (IMAG) for kapitler uten egen kapittelfil i `modules/<fag>/g/` | [Fellesmodul · Visualisering](_includes/felles/at/01-surfaces/02-plotting.md) |
| `g` | Gjøvik (IMAG). Laplace og optimering brukes også i Ålesund og Trondheim | [Laplace · Resonans](_includes/laplace/g/06-filters/04-resonance.md) |
| `g2024` | Alle tre modulene i IMAG2024. Diskret matematikk brukes også i IMAA2024 og IMAT2024 | [PDE · Ukesoppgave om bølger](_includes/pde/g2024/06-string/05-weekly-problem.md) |

For eksempel bruker [IMAG2023](courses/imag2023.yml) [kapitlet om tilpasning](modules/optimisation/g/optimisation-03-fit.qmd).
Endre oppgavene i [04-basic-python.md](_includes/optimisation/g/03-fit/04-basic-python.md).
En endring i en delt fil gjelder alle emnene som bruker den.

[Matematikkverksted](pages/guide-00-python.qmd) bruker `_includes/site/all/00-python/`.
Felles navigasjon, verktøylinje, nedlasting og bidragsytere ligger i
`_includes/site/`.

## Velg moduler

Filnavnet under `courses/` er emnekoden med små bokstaver. Emnekoden avgjør
studiestedet. Matematikkverksted følger alltid med. I `courses/imag2024.yml`
står modulene i den rekkefølgen studentene møter dem.

```yaml
modules:
  - felles/g2024
  - pde/g2024
  - discrete/g2024
```

| Emne | Etter fellesmodulen | Lånt fra Gjøvik i Ålesund og Trondheim |
| --- | --- | --- |
| 2012 | Laplacetransformasjon og fourieranalyse | `laplace/g` |
| 2022 | Partielle differensialligninger og fourieranalyse | Ingen |
| 2023 | Partielle differensialligninger og optimering | `optimisation/g` |
| 2024 | Partielle differensialligninger og diskret matematikk | `discrete/g2024` |

Ålesund og Trondheim låner disse tre modulene til de har egne. Utkastene ligger fortsatt i
`modules/<fag>/at/`, men ingen emner bruker dem. Et emne går over til egne kapitler når du
bytter linjen i `courses/`, for eksempel `discrete/g2024` med `discrete/at` i `courses/imaa2024.yml`.

Ellers deler Ålesund og Trondheim `at`, og Gjøvik bruker `g`. Velg én variant av hvert
fag i et emne. Fellesmodulen har egne kapitler for Gjøvik. I fourieranalyse har `g/module.yml` bare
`chapters-from`, så Gjøvik bruker kapitlene i `at`. Trenger Gjøvik sin egen versjon
av et kapittel, kopierer du kapittelfilen med samme navn til `modules/<fag>/g/`
og fanemappen til `_includes/<fag>/g/`. Bytt så `/_includes/<fag>/at/` med
`/_includes/<fag>/g/` overalt i de kopierte filene. Et emne tar bare med
kapitlets egen fanemappe, så hvert kapittel i `g` trenger sin egen mappe i
`_includes/<fag>/g/`. `python scripts/check-chapters.py` melder fra om en sti
som peker utenfor, og om en fanefil som ingen kapitler viser. Får
`modules/<fag>/g/` sitt første kapittel, legger du også til en seksjon for
`modules/<fag>/g/*.qmd` i sidemenyen i `_quarto.yml`. Ellers mangler kapitlet i
sidemenyen i forhåndsvisningen. De andre kapitlene kommer fortsatt fra `at`.

IMAG2022 og IMAG2023 bruker PDE i `modules/pde/g/` og `_includes/pde/g/`.
IMAG2024 har egne filer i `modules/pde/g2024/` og `_includes/pde/g2024/`.
De to versjonene kan redigeres uavhengig. Bygg dem med
`python scripts/build_courses.py imag2022 imag2023 imag2024`.

I begge versjonene har hver av de seks ukene en innledning, fire fagfaner
og en ukesoppgave med et eget kodevindu. Øverst velger studenten mellom
**Hovedløp** og **Gå i dybden**. **Basic python** har seks vurderte
oppgaver. I oppgave 6 sorterer studentene uttrykk eller beskrivelser ved å
dra dem på plass. Feilsøkingsoppgaven kommer i tillegg og gir ikke poeng.

### Endre innhold og oversikt

1. Finn modulens `module.yml`. Listen `chapters` gir rekkefølgen.
   Bruk korte navn som `grid` i listen. Står `grid` på andre plass i PDE,
   heter kapitlet `pde-02-grid.qmd` og mappen med fanene `02-grid/`.
   Flytter du et kapittel, må du også oppdatere filnavn, mapper, titler og lenker.
2. Legg nye kapitler i samme mappe som modulfilen. De eksisterende
   kapitlene viser hvordan du legger én `include` under hver fanetittel.
   Fanetittelen i fagkapitlene begynner med kapittel- og fanenummer, for
   eksempel `## 4.3 Fra hopp til impulser {#jumps}`. `python scripts/check-chapters.py`
   sjekker numrene i titlene. Filnavnene velger du selv. Numrene fra `01`
   holder rekkefølgen i GitHub, men en ny fane kan hete `02b-ny.md` uten at du
   gir de andre filene nye navn. Behold lenkemålet, for eksempel `#jumps`.
3. Skriv et spørsmål og et sammendrag under den samme nøkkelen i `overview`.
   Alle kursoversiktene henter teksten herfra. Byggingen stopper hvis
   beskrivelsen mangler.
4. `draft: true` merker prøveinnhold i sidemenyen, emneoversikten og kapitlene.
   Fjern linjen når modulen er ferdig, og oppdater tabellen over.
5. Bruk **Se også** for valgfrie lenker mellom kapitler. En slik lenke
   utelates hvis målkapittelet mangler. Vanlige lenker må virke i alle
   emnene som bruker siden.

## Navigasjon og kodevinduer

Bruk én `.panel-tabset` per side. Gi hver ny fane et lenkemål med noen få
engelske ord om innholdet, uten nummer, for eksempel
`## 7.3 Matrise og randverdier {#matrix}`. Da virker lenkene også når fanene
får nye numre. Gjør det samme for overskrifter du lenker til, og velg ord som
skiller målene på siden fra hverandre, for eksempel `#tangent-line` og
`#tangent-plane` i Taylor-kapitlet. Bruk `###` for underoverskrifter
i fanefilene (`##` gir en ny fane), og korte lenker i `.lesson-jumps` inne i
lange faner. Forrige og neste fane hentes fra overskriftene. Legg lenker til
beslektede temaer i `.lesson-related` etter fanene, for eksempel
`[Kroneckerprodukt](pde-07-poisson2d.qmd#matrix)`.

Du kan starte i hvilken som helst fane. Kodevinduene på en side bruker
samme Python-miljø. Ved fanebytte eller omstart kjører du vinduene i den
valgte fanen fra toppen. Endringer i en annen fane overføres ikke til
startkoden her.

Trenger en senere fane de samme beregningene, kopierer du koden inn i
fanens eget kodevindu. Det studentene ser i vinduet, er det som kjøres og
kommer med i Jupyter.

Gi hvert kodevindu og hver oppgave sin egen verdi for `#| label:`.
Etiketten har formen fag-kapittel-hva, med små engelske ord og bindestrek:
modulmappen, for eksempel `optimisation` (`guide` i Python-veiledningen),
fanemappen uten nummer og to eller tre ord om hva vinduet gjør, for eksempel
`pde-transport-characteristic-lines`. Feilsøkingsoppgaven i et kapittel heter
fag-kapittel-debug, for eksempel `fourier-series-debug`. Har to varianter av et
kapittel ulike feilsøkingsoppgaver, får den ene et ord eller to om oppgaven foran
`-debug`, for eksempel `pde-grid-second-difference-debug`. Ta ikke med
studiested eller numre som bare gir plassen på siden.
Bruk samme etikett når et kapittel deles mellom emner. Emnekoden og siden
skiller de lagrede svarene. Bygget stopper hvis en etikett brukes to ganger
på samme side eller lagring blir slått av. Et kodevindu uten etikett får en
etikett laget av koden, så studentene mister lagret kode når koden endres.
`scripts/check-examples.py` melder derfor fra om vinduer uten `#| label:`.
Gi funksjonene i oppgavene egne navn slik at eksemplene ikke overskriver
dem i Jupyter.

`python scripts/check-examples.py` kjører kodevinduene i hver fane ovenfra
og ned, slik en student gjør, og stopper ved første feil i fanen. Skal et
vindu vise en feil, for eksempel `ZeroDivisionError`, skriver du linjen
`# forventet feil` i vinduet. Da kjøres det, men feilen meldes ikke.

### Lagrede svar ved redigering

Nettleseren lagrer svar lokalt i den profilen studenten bruker. CTM finner
et svar igjen ved hjelp av emne, sidesti og `#| label:`. Forhåndsvisningen
og den publiserte utgaven har hver sin emnenøkkel. Flytter du oppgaven til
en annen side eller gir den en ny etikett, finner CTM ikke det gamle svaret
på det nye stedet. Du kan endre rekkefølge og flytte oppgaven mellom faner
på samme side så lenge etiketten og innholdet nedenfor er de samme.

| Hva endrer du? | Hva får studenten tilbake? |
|:--|:--|
| Navigasjon, stil eller tekst utenfor oppgaven | Svaret og resultatet kommer normalt tilbake. Se unntaket for vanlige kodevinduer. |
| Tekst, svarfelt, fasit eller en `#\|`-linje i en vanlig `math-exercise` | Den nye oppgaven har tomme felt. Det gamle svaret kan leses under **Vis svaret ditt**. Selv en språkretting inne i blokken kan utløse dette. |
| Opplysninger i en `py-exercise`, inkludert `task`, startkode, tester eller regler for tillatt kode | Den nye startkoden vises. Studenten kan hente frem sin tidligere kode. Endrer du bare de skjulte modelleksemplene etter testene, beholdes svaret. |
| Kode eller innstillinger i et vanlig `pyodide-python`-vindu | Tidligere kode tilbys separat. Dette kan også skje når du endrer tekst som automatisk inngår i konteksten for KI-tilbakemelding. |
| Vurderingskoden får en ny versjon mens selve oppgaven er uendret | Svaret fylles inn. Det gamle resultatet merkes som utdatert. |

Utdaterte resultater teller først etter en ny **Sjekk**. Lagringen er ingen
versjonshistorikk. Be studenten kopiere det gamle svaret før det lagres et
nytt. [Matematikkverkstedet](pages/guide-00-python.qmd#export) forklarer dette
for studentene.

For å kontrollere en endring kan du sammenligne `ctm-store-manifest` i
gammel og ny HTML. Finn samme `id` på samme side og sjekk `source` for
oppgaveinnholdet og `grader` for vurderingskoden. For oppgaver med flere
varianter sjekker CTM også hvilken variant studenten fikk.

## Basic python

Hvert fagkapittel slutter vanligvis med en fane for **Basic python**. Hvis
den er fane nummer fem, heter filen `05-basic-python.md`. Behold
`{#basicpython quiz=basic-python}` i fanetittelen. Da viser CTM Assessment
framdrift og delpoeng. Studenten kan trykke på et nummer for å gå til oppgaven.

Et ferdig kapittel har vanligvis fem vurderte oppgaver og et prøvekapittel én.
I PDE på Gjøvik er en Parsons-oppgave nummer 6 i framdriftslinjen.
Bruk `py-exercise`. Hver oppgave kjøres for seg og har et ferdig funksjonshode.
I de tre første oppgavene erstatter studenten `pass` med egen kode.
I oppgave 4 og 5 endrer studenten et program som allerede kan kjøres.
Forklar hva studenten skal endre og hva funksjonen skal returnere.

I fellesmodulen sperrer `py-exercise.forbidden-imports` import av SymPy
i de vurderte oppgavene. Studentene kan fortsatt bruke SymPy i kodevinduene.

På Gjøvik har fellesmodulen korte spørsmål i fagfanene og åtte oppgaver i
**Regn for hånd** før **Basic python**. Den siste fanen, **Ukesoppgave**,
følger målinger langs en sykkelvei. Lenk dit fra det relevante fagavsnittet.
Bruk `::: {.reading-step title="Gå i dybden · …"}` til valgfrie utledninger
og forsøk. La spørsmålene og det studenten trenger for å besvare dem være
synlige i **Hovedløp**. Bruk `{.math-exercise}` med én unik
etikett per oppgave. Overskriften `## 1.4 Regn for hånd {#by-hand quiz=by-hand}`
gir oppgavene en egen framdriftslinje. IMAG2012, IMAG2022 og IMAG2023 bruker
`modules/felles/g/` og `_includes/felles/g/`. IMAG2024 har egne kapitler i
`modules/felles/g2024/` og egne faner i `_includes/felles/g2024/`.
Variantene deler skriptene i `figures/` og kan redigeres uavhengig.
Kjør `python scripts/check-felles.py` for å kontrollere
emnevalgene, høydene, stigningene og anslagene.
Bygg alle fire emnene med
`python scripts/build_courses.py imag2012 imag2022 imag2023 imag2024`.

### Kodeblokker

Skriv ` ```{.py-exercise} ` for en vurdert oppgave og
` ```{.pyodide-python} ` for et kodevindu. Punktumet gjør at Quarto
leser blokken som kode som tillegget skal behandle.
`python scripts/check-chapters.py` kontrollerer at det fortsatt er minst
200 vurderte Python-oppgaver og 222 kodevinduer i kapitlene.

Behold oppgavens etikett når du redigerer. Legg testene etter `## TESTS ##`,
en modelløsning etter `## RIGHT ##` og en vanlig feil etter `## WRONG ##`.
Quarto kjører modelløsningen og hver vanlig feil mot testene når siden bygges,
også i `quarto preview`, og stopper med oppgavens etikett hvis de ikke stemmer.

Skriv én test per linje under `## TESTS ##`, for eksempel
`check(dobbel(3), 6)`. En kort melding kan si hvilken kontroll som feilet.
`check(dobbel(3), 6, "Kontroller resultatet for inndata 3.")`. Uten melding viser
oppgaven forventet verdi og hva funksjonen ga. Bruk `tol=` for å
endre toleransen. Den er vanligvis `1e-8` ganger den største av 1 og
absoluttverdien av fasiten. Hver setning der teller
som en test i poengsummen. En `import` eller en hjelpefunksjon gir derfor
gratis delpoeng og flytter numrene i meldingene om tester som feiler.

### Feilsøking

I ferdige kapitler i PDE og fourieranalyse, og på Gjøvik også i fellesmodulen,
Laplace og optimering, får studentene også en feilsøkingsoppgave. De retter en feil i et vanlig
kodevindu uten automatisk vurdering. Opplys om feilen i oppgaveteksten og i en
kodekommentar. La studenten finne rettingen. Hold statiske hint og løsningen
utenfor studentens side.

Feilen skal ligge i metoden fra kapitlet, ikke i en skrivefeil. Programmet
kjører uten feilmelding, men skriver ut et resultat som avviker fra det
oppgaveteksten sier at vi skal få. Rettingen er én endring i én linje.
Feilen, rettingen og det riktige resultatet for hver oppgave står i
[`notes/feilsoking.md`](notes/feilsoking.md), som ikke publiseres. Oppdater
tabellen der når du endrer en oppgave. Skriv ikke løsningen i en
HTML-kommentar: den publiseres i sidekilden.

### KI-tilbakemelding

`py-exercise.feedback` i [`_quarto.yml`](_quarto.yml) gir de vurderte oppgavene
en knapp for KI-tilbakemelding. Behold `#| task:` og legg den matematiske
beskrivelsen rett før kodeblokken under samme overskrift. Det gjelder også
feilsøking og ukesoppgaver.

[`feedback/basic-python.yml`](feedback/basic-python.yml) gir fire nivåer
av hjelp for vurderte Python-oppgaver. I kodevinduer velger du en av
[veiledningene for åpne oppgaver](feedback/investigations.yml) med
`#| feedback-policy:`. Bruk `python-debugging` til feilsøking,
`measurement-study` til målingene på sykkelveien og `pde-investigation`
til ukesoppgavene i PDE på Gjøvik. De gjennomgåtte eksemplene bruker
standardinnstillingene i CTM.

`reset-on-run: false` lar studenten prøve koden mellom hintene. Etter nivå
fire gjentas samme nivå. På alle nivåer ber vi KI om å veilede studenten
uten å gi fasiten eller den rettede koden.

## Matplotlib i kodevinduene

La studentene se koden som tegner figuren. Start med et spørsmål de kan
undersøke ved å endre én verdi. Her er to eksempler du kan bruke som mal.

- **En kurve.** I [fellesmodulen, fane 1.2](_includes/felles/at/01-surfaces/02-plotting.md#fra-punkter-til-en-kurve)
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
Kontroller vinduene med `python scripts/check-examples.py`.

## Interaktive figurer

I diskret matematikk i IMAG2024 ligger hver figur i en `.jsxgraph`-blokk
i fanens Markdown-fil. Se [tabellen over filer og programmer](_includes/discrete/g2024/03-proof/01-quantifiers.md).
Blokken henter [felles oppsett](_includes/site/discrete-board.jsxgraph) med
Quartos `include`. Bruk JSXGraph til både tegning og kontroller. Unngå egne
HTML-filer og frittstående skript. Prøv alle figurene med
`python tests/check-discrete.py http://localhost:8000/imag2024` når du serverer
`site/` på port 8000.

Noen eldre figurer i andre emner henter fortsatt en HTML-fil fra fanen.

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

### Utforsk flater i matematikkverkstedet og fellesmodulen

Bruk en tom JSXGraph-blokk i Markdown for å vise flaten og kartet sammen.
Velg en formel, et startpunkt og hva studenten skal undersøke.

````markdown
Hvordan endrer høyden seg når du beveger deg langs en sirkel om origo?

```{.jsxgraph #bowl-map scene="explorer" expression="x^2+y^2" x="1" y="0" fallback="Skålen z = x² + y² og et kart med punktet (1, 0)."}
```
````

Bruk et eget engelsk navn etter `#` for hver figur. Med
`overlays="gradient,direction"` vises begge pilene fra start.
`overlays="plane"` viser tangentplanet. Beskriv forsøket på norsk i
`fallback` for skjermlesere og utskrift. Se [fanen Utforsk flater](_includes/site/all/00-python/02-surface-explorer.md).

Kjør `python scripts/setup.py` etter en versjonsendring. Skriptet installerer
[filteret for figurene](https://github.com/aacchhee/jsxgraph-quarto/tree/3b24bf16f1f9d7c7aa686286ea449297b242dcb0)
ved siden av CTM. Nettleseren laster figuren når den kommer til syne.
[Lisensen for filteret](figures/jsxgraph3d/LICENSE-quarto.txt) følger med i alle emner.

### 3D-figurene i fellesmodulen på Gjøvik

`figures/felles3d.js` kobler en roterbar flate til en tegning og en avlesning.
I starten av første kapittel kobler [målespissen](figures/jsxgraph3d/probe.js)
skålen til et kart. Velg et sted med skyveknappene eller dra punktet i kartet.
**Senk spissen** måler høyden over bunnen. Flytter du punktet, løftes spissen
før neste måling.

Flaten har sin egen ramme i `figures/jsxgraph3d/board.html`. Den laster de lokale
filene fra [JSXGraph](https://github.com/aacchhee/jsxgraph/tree/dafad931414e5201914b6a6895816ecdd6d8b92b)
som [Quarto-tillegget](https://github.com/aacchhee/jsxgraph-quarto/blob/3b24bf16f1f9d7c7aa686286ea449297b242dcb0/surface-runtime.json)
angir. Disse filene følger [MIT-lisensen](figures/jsxgraph3d/LICENSE.MIT).
Figurene bruker ingen ekstern tjener. Vanlige CTM-oppgaver beholder sin versjon av JSXGraph.

[Versjonsfilen](scripts/jsxgraph3d.json) angir begge revisjonene. Hent `feature/linked-surface`
i begge repositoriene. Bruk revisjonen i `surface-runtime.json` fra Quarto-tillegget
etter å ha sjekket at den finnes i historikken til denne grenen i JSXGraph.
Fest begge med full Git-ID selv om kjernen har kommet lenger.
Filteret beregner versjonen fra både `jsxgraph-surface.js` og
`jsxgraph-time.js`. Ta med begge filene når du oppdaterer flateutforskeren.
Etter installasjonen kan du bygge alle tolv emner uten nett med
`python scripts/build_courses.py`.
`python scripts/check-jsxgraph3d.py` kontrollerer de lokale filene.
For å etterprøve bygget kan du hente de to revisjonene i nabomapper og følge
[byggeveiledningen](https://github.com/aacchhee/jsxgraph-quarto/blob/3b24bf16f1f9d7c7aa686286ea449297b242dcb0/docs/surface.md).
Med Node 24 kjører du `npm ci && make core surface` og deretter
`python scripts/sync-surface.py --core ../jsxgraph` i de respektive
mappene. Kjør deretter følgende fra denne prosjektmappen.

```sh
python scripts/check-jsxgraph3d.py --sources ../jsxgraph ../jsxgraph-quarto
```

## Bygg emnesidene lokalt

Bruk Git, Python 3.12 og Quarto 1.8.27 (som CI). Kjør kommandoene fra rotmappen
i et virtuelt Python-miljø. Installer tilleggene én gang for alle emnene.

```sh
python3 -m venv .venv              # Windows: py -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python scripts/setup.py
```

Start Quarto fra det samme miljøet. Før hver bygging sjekker
`scripts/check-setup.py` at tilleggene er installert i riktig versjon og at
NumPy, SciPy og Matplotlib finnes. Ellers stopper Quarto med en kort melding,
for eksempel «Kjør python scripts/setup.py først». Uten disse pakkene ville
Quarto hoppe over kontrollen av oppgavene uten å si fra.

`quarto-extensions.yml` velger én versjon av CTM Assessment. Pakken
velger notebook, biblioteker og øvrige tillegg. Kjør oppsettet på nytt
når versjonen endres. Se de installerte versjonene i
`.private-extensions/resolved-repos.json`. Hold de genererte mappene utenfor Git.

[CTM Assessment](https://github.com/Erasmus-CTM/ctm-assessment/tree/9665d6ce3171aebf22f42340c2a165178d781a1e)
velger `ctm-libs` (`308dd024b`) og `pyodide-interaktiv` (`7f028b1fa`)
med filvelger og leser for Measurement CSV. Ingen ekstra overstyring er nødvendig.
Bare Matematikkverksted bruker `persist-files: true`. De to kodevinduene for
CSV-filer i Måledata viser **Filer** og deler arbeidsmappe med resten av siden.
Nettleseren lagrer CSV-filene for dette emnet uavhengig av lagrede svar.

En annen versjon kan prøves med
`python scripts/setup.py --review-refs ctm-assessment=<full commit>`. Kontrollen
godtar den til `ref` i `quarto-extensions.yml` endres.

```sh
python scripts/build_courses.py --jobs 2
python -m http.server 8000 --directory site
```

Åpne [emneoversikten](http://localhost:8000/). For å arbeide med to emner
kan du kjøre `python scripts/build_courses.py imag2024 imat2022`.
Oversikten viser da de to emnene. Kjør uten emnekoder for å bygge hele
oversikten på nytt.

Når du har bygd IMAG2024 og startet webserveren, kan du teste alle 30 fanene i diskret matematikk
med Playwright og Chromium. Kjør `python tests/check-discrete.py http://localhost:8000/imag2024`.

Stopper Quarto, skriver skriptet hele loggen for emnet og til slutt én linje
med emne, side og feil. Lenker som ikke virker, kommer som en liste. Med
`DEBUG=1` får du også Python-sporingen.

Hvert emne har sin egen mappe, for eksempel `site/imag2024/`. Quarto bygger
bare de valgte kapitlene i et midlertidig prosjekt. Hvert emne får egen
søkefil, innholdsfortegnelse, oversikt og nøkkel for lagrede svar.

GitHub Actions lagrer hele `site/` som artefakten `courses`. En lokal
webserver kan bruke denne mappen direkte.

Kjør `python scripts/build_courses.py --preview` for å bygge samme versjon
som på `dev`. Den bruker også `site/`. Kjør uten `--preview` for å bygge
den ordinære emneoversikten igjen.

### Når en åpen side blir oppdatert

Etter publisering sjekker nettleseren `versions.json` når siden åpnes,
når du kommer tilbake til den og hvert femte minutt mens den er synlig.
Hvert emne og emneoversikten har sin egen fil. Forhåndsvisningen og den
publiserte utgaven sjekker hver sin versjon.

**Oppdater nå** laster inn den nye siden i samme fane. Lagre arbeidet
først. Python starter på nytt, så du må kjøre koden på nytt for å gjenskape
variablene. **Senere** skjuler varselet for denne endringen mens siden er
åpen. Varselet laster aldri siden på nytt av seg selv.

Bygget setter inn varselet i ferdig HTML. Du trenger ikke gjøre noe i
kapittelfilene. [Byggeskriptet](scripts/page_versions.py) gir lokale
ressurser nye adresser når innholdet endres. Filer som laster hverandre,
for eksempel flateutforskeren og JSXGraph, får en felles versjonert mappe.
Siden får en ny versjon når innholdet eller ressursene den bruker, endres.

### Forhåndsvis kapitlene

`quarto preview modules/<fag>/<sted>/<kapittel>.qmd` viser ett kapittel. Før
siden åpnes, bygger Quarto alle kapitlene som mangler eller er eldre enn kilden.
Første gang, og etter en `git pull` som endrer mange kapitler, tar det noen
minutter, og forhåndsvisningen stopper hvis ett av kapitlene feiler. Etterpå
tar et kapittel omtrent ti sekunder. Kjør gjerne `quarto render` én gang etter
`python scripts/setup.py` (2–3 minutter). `quarto render modules/<fag>/<sted>/<kapittel>.qmd`
bygger bare dette kapitlet, på omtrent ti sekunder, og er den raske kontrollen
som ikke avhenger av de andre kapitlene.

Sidemenyen viser alle modulene, med én seksjon per modulmappe med kapitler i
`_quarto.yml`. `modules/fourier/g/` har ingen egne kapitler og derfor ingen seksjon. Får en modulmappe sine første kapitler,
legger du til en seksjon der. Ellers mangler kapitlene i sidemenyen i
forhåndsvisningen. Emnebyggene lager sin egen meny.
Lenker til kapitler i andre moduler virker bare i emnebyggene. I
forhåndsvisningen gir de linjer som `WARN: Unable to resolve link target`.
Emnebyggingen sjekker alle lenkene.

`quarto preview` ser ikke endringer i fanefilene under `_includes`. Lagre
kapitlets `.qmd`-fil under `modules/` på nytt, eller stopp og start
`quarto preview` igjen. Noen editorer lagrer ikke en fil som ikke er endret.
Etter noen sekunder viser du endringen ved å laste siden på nytt i
nettleseren. En endring i selve `.qmd`-filen vises av seg selv.

Python-veiledningen ligger i `pages/` med nummer `00` og brukes i alle emner.

Kjør kodevinduene ovenfra og ned i hver fane. Prøv også en endring
uten å kjøre cellen. Velg **Last ned som Jupyter-notatbok (.ipynb)** og
sjekk at den nye koden er med. Bruk Jupyter med NumPy og Matplotlib
for å kjøre notatboken fra starten. I de enkelte emnene kan du også trenge
SciPy og SymPy. Se [veiledningen om eksport](pages/guide-00-python.qmd).

CI kjører alle `scripts/check-*.py`. Du kan kjøre dem lokalt:

```sh
python scripts/check-examples.py   # alle kodevinduene, fane for fane
python scripts/check-chapters.py   # fanenumrene, include-linjene, filene og kodeblokkene
python scripts/check-setup.py      # tilleggene og Python-pakkene
```

### Fourieranalyse på alle tre studiesteder

Alle seks emnene med nummer 2012 eller 2022 deler kapitlene og beskrivelsene i
`modules/fourier/at/`. IMAG2012 og IMAG2022 henter dem med `chapters-from` i
`modules/fourier/g/module.yml`, bortsett fra kapitler som har en egen
kapittelfil med samme navn i `modules/fourier/g/`. Hvert av de fem ukekapitlene samler to
forelesninger fra Ålesund. Bygg alle seks med
`python scripts/build_courses.py imaa2012 imat2012 imag2012 imaa2022 imat2022 imag2022`.
Lydforsøket lager tonene i nettleseren.

### Laplacetransformasjon på Gjøvik

IMAG2012 bruker de seks kapitlene i `modules/laplace/g/`.
Rediger tekst, kodevinduer og oppgaver i fanefilene under `_includes/laplace/g/` og
oppdater beskrivelsen i `module.yml` når innholdet endres. Hvert kodevindu
kan kjøres for seg. Bygg emnet med `python scripts/build_courses.py imag2012`.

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
Har du endret tegnekoden, kjører du koden fra vinduet med Python på din egen
maskin (for eksempel i Jupyter) i mappen til fanen. Bytt ut `plt.show()` med
`fig.savefig(...)` og samme filnavn, for eksempel
`fig.savefig("bowl.webp", dpi=160, bbox_inches="tight", pil_kwargs={"quality": 93})`.
I Jupyter og i et vanlig figurvindu lukker `plt.show()` figuren, så `plt.savefig(...)`
etter `plt.show()` lagrer et tomt bilde.
I nettleseren havner filen bare i Pyodides minne.
Bruk `dpi=160` og `quality` 93 for `bowl` og `baner`, og `dpi=125` og `quality` 87
for de andre figurene.

## Lisens

Med mindre annet er angitt, er originalt materiale i dette prosjektet og
på emnesidene, inkludert tekst, figurer, oppgaver og kode, publisert under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en).
Se [LICENSE](LICENSE) for hele lisensteksten. Tredjepartsmateriale og
avhengigheter beholder sine egne lisenser og krav til kreditering.

Bidragsyterne står i [den felles oversikten](_includes/site/contributors.md).
Listen vises på forsiden av hvert emne.
