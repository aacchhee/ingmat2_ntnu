# Arbeid med Matematikk for ingeniørfag 2

## Fra redigering til publisering

`dev` er standardgrenen. Små språkrettinger kan legges direkte i `dev`.
For andre endringer følger vi denne arbeidsflyten.

1. Lag en arbeidsgren fra oppdatert `dev`. Kjør kontrollene og bygg berørte emner.
2. Åpne en pull request til `dev`. Gå gjennom endringene og vent på grønne
   kontroller før du slår sammen.
3. Vent til **Build and publish** og GitHub Pages er ferdige. Kontroller de
   endrede sidene i [forhåndsvisningen](https://aacchhee.github.io/ingmat2_ntnu/previews/courses/).
4. La eieren vurdere forhåndsvisningen. Når eieren er fornøyd og vil publisere,
   åpner du en pull request fra `dev` til `main`. Den tar med alle endringer
   siden forrige publisering. Kontroller hele forskjellen og behold `dev`.

## Kursdesign

«Se det, se det i kode» er utgangspunktet. Vis ideen først som matematikk
og deretter i et kodevindu som forklarer regnestykket. Bruk én kolonne i alle emner, også på
brede skjermer. La forklaring, formel og spørsmål stå over kodevinduet.
Gi vinduet hele bredden. Spør hva studenten venter å se før koden kjøres. Be studenten endre én størrelse og
forklare forskjellen med ord, enheter og fortegn.

I kapitlet om varmeledning kan studenten først lese av temperaturen til
venstre, i midten og til høyre. Skriv deretter Euler-steget med de samme
tre størrelsene i Python. Les alle tre fra den gamle raden, og skriv
resultatet i en ny rad. La studenten undersøke hva som skjer hvis naboene
er like varme som midtpunktet. Slik viser koden både hva formelen betyr
og hvordan vi kan kontrollere den.

## Oppgaver og hint

La studenten skrive inn et tall eller et matematisk uttrykk når svaret kan
gis slik. Unngå flervalg og oppgaver der studenten skriver nummeret på et svar.

Hver oppgave skal kunne leses for seg. Oppgi nødvendige data, formler og
enheter, og si hva hvert felt spør etter. Når du skifter eksempel eller fagfelt,
forklar kort hva vi vil finne ut og hvordan det nye eksemplet hjelper oss.

La studenten skrive inn det de faktisk har funnet, ikke antallet eller summen.
En mengde skrives som en liste med `#| mode: set`, en matrise med `mat[…]` og en
sannhetstabell som en vanlig Markdown-tabell med felt i rutene. Gi andre svarfelt
sin egen linje med navn, spørsmål eller likhetstegn foran. Det blir navnet på
feltet i tilbakemeldingen. Skriv sannhetsverdier og bitkoder som kode, `0`, `1`
og `101`, så null og én ser like ut overalt. Spør om et antall bare når antallet er selve svaret.
Sett «forklar» og «begrunn» utenfor boksen, der ingenting blir kontrollert.
I Python-oppgaver viser du ett kall og hva det skal gi.

Unngå som hovedregel fasit og ferdig utregnede løsninger i oppgaveteksten.
La studenten be om hint gjennom CTMs KI-tilbakemelding. Bruk `#| task:` til
å beskrive målet og velg `#| feedback-policy:` etter oppgavetypen.
Bruk `python-debugging` til feilsøking, `measurement-study` til måleoppgavene
og `pde-investigation` til ukesoppgavene i PDE. Vurderte Python-oppgaver
bruker `basic-python` som standard. La studenten selv fullføre regnestykket,
skrive koden og begrunne svaret. Behold modelløsninger som bygget bruker
til å kontrollere testene.

## Skrivestil og filer

- Skriv norsk bokmål. Bruk korte setninger og forklar nye fagord. Følg
  skrivemåten i nabofanene. Bruk desimalkomma i løpende tekst og punktum i Python.
- Finn emnet i `courses/` og kapitlet i modulens `module.yml`. `at` er felles
  for Ålesund og Trondheim, `g` er Gjøvik. Følg `chapters-from` til modulen
  som eier filene. Ålesund og Trondheim låner `laplace/g`, `optimisation/g` og `discrete/g2024`
  fra Gjøvik til de har egne kapitler. IMAG2022 og IMAG2023 bruker `pde/g`.
  IMAG2024 har egne kapitler i `felles/g2024`, `pde/g2024` og `discrete/g2024`. Rediger versjonene hver for seg.
- Skriv fanetittelen i kapittelfilen i `modules/`, for eksempel
  `## 2.3 Andrederivert {#second-derivative}`. Første tall er kapitlet,
  andre tall er fanens plass i kapitlet. Bruk én Markdown-fil per fane i
  `_includes/<fag>/<sted>/<nn-kapittel>/`. Ta den inn med en egen
  `{{< include /_includes/… >}}`-linje under overskriften.
- Bruk engelske ankre og entydige engelske etiketter på formen
  `<subject>-<chapter>-<what>`, for eksempel `pde-rod-euler-step`.
  Behold etablerte etiketter når du redigerer. Lagret arbeid er knyttet til dem.
- Bruk `{.pyodide-python}` for kodevinduer og `{.py-exercise}` for vurderte
  oppgaver. Gi hvert vindu en `#| label:`. Vinduer i en fane kjøres ovenfra
  og ned. Hver vurdert oppgave må virke for seg selv.
- Skriv én test per linje etter `## TESTS ##`, for eksempel `check(dobbel(3), 6)`.
  Et tredje argument kan si hvilken kontroll som feilet. Velg `tol=` ut fra
  nøyaktigheten i oppgaven. Ta med en modelløsning etter `## RIGHT ##`
  og en vanlig feil etter `## WRONG ##`. Bygget prøver begge mot testene.
- Unngå rå HTML i Markdown- og Quarto-filer. Bruk en tom JSXGraph-blokk med
  `scene="explorer"` for flater med konturkart. Legg andre interaktive figurer
  i egne filer og skriptene i `figures/`. Følg eksemplene i README.
  Kontroller at figuren virker med tastaturet og at aksene viser riktig
  størrelse og enhet.
- Installer med `python scripts/setup.py`. Kjør `python scripts/check-setup.py`
  for versjonene, `python scripts/check-chapters.py` for fanenumre, filer,
  kodeblokker og antall vinduer, og `python scripts/check-examples.py` for
  Python-koden. Bygg berørte emner med `python scripts/build_courses.py`
  fulgt av emnekodene i små bokstaver. Uten emnekoder bygges alle tolv.

## Valgfri fane med Python-oppgaver

En fane med **Basic python** passer når studentene kan øve på ideen i
kapitlet. Den er ikke nødvendig i alle kapitler. Bruk tre oppgaver der
studenten fyller inn kode, og to der studenten endrer et program som
allerede virker. I PDE på Gjøvik kommer så en Parsons-oppgave som teller som
nummer 6 i framdriftslinjen 1–6. Avslutt med feilsøking i et vanlig
kodevindu uten poeng. Beskriv symptomet, og hold rettingen utenfor fanen.

Bruk gjerne NumPy allerede i fellesmodulen. Begynn med noen få målinger
som studenten kan sjekke for hånd. Bruk arrayer når de gjør sammenhengen
mellom punkter eller tidssteg tydelig.
Bruk komplekse tall bare i Laplace og Fourier.
