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

Kjør kodevinduene ovenfra og ned på hver side. Prøv også en endring
uten å kjøre cellen. Velg **Last ned som Jupyter-notatbok (.ipynb)** og
sjekk at den nye koden er med. Bruk Jupyter med NumPy og Matplotlib
for å kjøre notatboken fra starten.

GitHub Actions bygger og kontrollerer endringsforslag. Bare en oppdatering
av `main` publiserer det kontrollerte nettstedet på GitHub Pages.

### Navigasjon

Bruk én `.panel-tabset` per side. Gi nye PDE-faner stabile mål som
`## 7.3 Kroneckerprodukt {#pde-10-3}`. Bruk vanlige underoverskrifter
og korte lenker i `.lesson-jumps` inne i lange faner. Forrige og neste
fane hentes fra overskriftene. Legg lenker til beslektede temaer i
`.lesson-related` etter fanene, for eksempel
`[Kroneckerprodukt](page12.qmd#pde-10-3)`.

Fanene deler Python-tilstand. En lenke til en annen side åpner et eget
Python-miljø. Oppgi hvilke tidligere kodevinduer som må kjøres når et
eksempel bygger på dem. Kjør `python scripts/check-course.py` etter
rendering for å kontrollere fanene og lokale lenker med fragment.

### Grunnoppgaver

Hver fagdel avsluttes med fanen `#grunnoppgaver`. De fem oppgavene i
`_includes/skills/` bruker `py-exercise` og deler ingen variabler med
kodeeksemplene. De tre første har bare en kommentar i redigeringsfeltet.
De to siste har kjørbar startkode som skal endres.

Behold oppgavenes etiketter når du redigerer, slik at studentene finner
igjen lagrede svar. Ta med en modelløsning etter `## RIGHT ##` og en
vanlig feil etter `## WRONG ##`. Quarto kontrollerer dem under rendering.

Nummereringen starter på 1 i hver modul. Behold eksisterende mål som
`#pde-10-3` selv om nummeret på fanen endres. Da virker gamle lenker.
