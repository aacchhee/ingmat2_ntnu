# Matematikk for ingeniørfag 2

Kurset bygges med Quarto og CTM Assessment. Bruk Git, Python 3.12 og
Quarto 1.8.27. Kjør kommandoene fra rotmappen i et virtuelt Python-miljø.

```sh
python -m pip install -r requirements.txt
python scripts/setup.py
quarto render
python scripts/check-course.py
quarto preview
```

`quarto-extensions.yml` velger én versjon av CTM Assessment. Pakken
velger notebook, biblioteker og øvrige tillegg. Kjør oppsettet på nytt
når versjonen endres. Se de installerte versjonene i
`.private-extensions/resolved-repos.json`. Hold de genererte mappene utenfor Git.

Rediger sidene i `pages/` og eksemplene i `_includes/`.
[Figurveiledningen](MATPLOTLIB_STYLE_GUIDE.md) viser hvordan du lager
plott og animasjoner som virker både på nettsiden og i Jupyter.

Kjør kodevinduene ovenfra og ned i hver fane. Prøv også en endring
uten å kjøre cellen. Velg **Last ned som Jupyter-notatbok (.ipynb)** og
sjekk at den nye koden er med. Bruk Jupyter med NumPy og Matplotlib
for å kjøre notatboken fra starten.

GitHub Actions bygger og kontrollerer endringsforslag. Bare en oppdatering
av `main` publiserer det kontrollerte nettstedet på GitHub Pages.
Etter overgangen publiseres samme versjon også på `previews/ctm-assessment/`
slik at delte lenker til kapitler og faner fortsatt virker.

### Navigasjon

Bruk én `.panel-tabset` per side. Gi nye PDE-faner stabile mål som
`## 7.3 Matrise og randverdier {#pde-10-3}`. Bruk vanlige underoverskrifter
og korte lenker i `.lesson-jumps` inne i lange faner. Forrige og neste
fane hentes fra overskriftene. Legg lenker til beslektede temaer i
`.lesson-related` etter fanene, for eksempel
`[Kroneckerprodukt](page12.qmd#pde-10-3)`.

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

Hver fagdel avsluttes med fanen **Basic python** (`#basicpython`). De fem oppgavene i
`_includes/skills/` bruker `py-exercise` og deler ingen variabler med
kodeeksemplene. Alle fem har et ferdig funksjonshode. I de tre første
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
delpoeng. `_includes/navigation.html` flytter de samme fem knappene inn
i fanen på både små og store skjermer. Ingen egen poengsum lagres.

Hvert PDE-kapittel har også en sjette oppgave om feilsøking. Den bruker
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
