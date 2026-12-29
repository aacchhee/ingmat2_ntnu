Disse fanene tilhører IMAG2024. Rediger overskriftene i `modules/felles/g2024/` og
innholdet i den tilhørende mappen her. Ålesund og Trondheim har egne filer i
`_includes/felles/at/`.

Hvert kapittel har korte spørsmål underveis. I **Regn for hånd** får studentene
åtte oppgaver med automatisk kontroll. **Basic python** har fem programmeringsoppgaver
og et kodevindu for feilsøking. Se [lærernotatene](../../../notes/feilsoking.md)
for rettingene.

Målingene på tomta går igjen i tre faner.

- [Fra måletabell til flate](01-surfaces/03b-measured-surface.md) regner om råverdiene til meter.
- [Gradienten fra måledata](02-partials/03b-measured-gradient.md) bruker de samme høydene langs to stier.
- [Hvor godt treffer anslaget?](04-taylor/03b-prediction-errors.md) bruker startpunktet og naboene fra kapittel 2. Hold kontrollmålingene utenfor beregningen av planet.

Kjør `python scripts/check-felles.py` fra prosjektroten når du endrer målingene.
Kontroller også tabellene og håndregningen mot utskriftene.
