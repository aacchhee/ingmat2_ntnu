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
