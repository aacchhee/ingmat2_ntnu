# Felles i IMAG2024 · tre uker med målinger

Hver uke har én forelesning og én veiledet økt på 45 minutter hver. Bruk lenkene
i kapittelinnledningene. De leder til det gruppene trenger den dagen.
Kapittel 3 og 4 deler uke 3. Sett av tid til å la studentene forklare et valg
før de tar med metoden til prosjektet. Alle forsøkene kan kjøres i nettleseren.

| Uke | Forelesning, 45 min | Veiledet økt, 45 min |
|---|---|---|
| 1 | 15 min med målespissen i skålen, 20 min med snitt og nivåkurver, 10 min med kalibrering | 15 min sammen fra råverdi til høyde, 20 min i par med profiler og kart, 10 min om gjentakelser og kontrollpunkter |
| 2 | 10 min med enhetsvektoren, 10 min med sentraldifferanser, 15 min med gradient og tangentplan, 10 min med kjerneregelen | 10 min sammen om naboene, 25 min i par med nordkomponenten, et anslag og ett valg, 10 min der parene begrunner valget |
| 3 | 15 min med snitt og sadel, 10 min med andrederivertstesten, 10 min med rand, 10 min med anslag på to avstander | 5 min sammen med ett avvik, 30 min i par med kontrollmålinger og egne anslag, 10 min med tre målinger på en linje før PDE |

## Hva skal gruppene kunne vise?

- **Uke 1.** Finn igjen 10,46 m i [tabellen, begge profilene og kartet](01-surfaces/03-applications.md).
  Ved bytte av indeksene får vi 10,04 m. Be paret holde av et nytt sted før
  beregningen. En ny måling på samme sted undersøker hvor godt målingen kan gjentas.
- **Uke 2.** Alle skriver én sentraldifferanse og fullfører høydeanslaget i
  [2.3](02-partials/03-gradient.md). Bytt på å forklare og skrive. Velg så ett av forsøkene under.
- **Uke 3.** Begynn med [randen av tomta](03-extrema/03-optimisation.md).
  Et største måletall i et hjørne forteller lite om stasjonære punkter.
  Skriv ned 10,27 og 10,31 m før dere viser [kontrollen i 4.3](04-taylor/03-several-variables.md).
  Ved 0,5 m er gjennomsnittsavviket −3,3 mm og gjennomsnittet av absoluttavvikene
  10 mm. Ved 2,5 m er tallene −40 og 40 mm. Spør hva dere kan si om
  krumningen når også stigningstallene er anslag.

| Valg i uke 2 | Spørsmål til paret | Tall til læreren |
|---|---|---|
| A1 · to stier | Endrer rådet seg når dere bruker den lokale stigningen ut fra hver sving? | Største delgjennomsnitt er 5,33 % på A og 6,67 % på B. Største lokale startanslag er 6,67 % på A og 6,00 % på B. Ingen av dem garanterer maksimal stigning mellom punktene. |
| A2 · to vinkler | Kan én ny avlesning bekrefte at lysnivået økte? | +1° sving og −1° vipp gir et anslag på +1,8 lx. De tre avlesningene spriker med 2 lx. |
| A3 · [to innstillinger](02-partials/02-partials.md) | Hvor langt flytter pakken seg ved hver endring? | Fem prosentpoeng gir 6 cm, 0,1 s gir 3 cm. Sammenlign med motsatte fortegn på platen i 4.3. |

## Videre arbeid

Bruk **Regn for hånd**, **Basic python** og **Sykkelveien** som øving etter
fellesøktene. De fire delene av Sykkelveien kan også brukes som alternativ
til arbeid med egne målinger. Hvert kapittel har åtte oppgaver i Regn for hånd,
fem i Basic python og [feilsøking uten poeng](../../../notes/feilsoking.md).

Før PDE 1 bør studentene kunne lese en rad som en profil og en kolonne som
målinger på ett sted over tid. I [2.5](02-partials/05-second-derivatives.md)
endres bare den midterste av tre høyder. La studentene forklare hvorfor det
påvirker den andre sentraldifferansen, mens den første er uendret i midten.
Bruk 4.1 og 4.2 før PDE 2 til å sammenligne Taylor-ledd ved motsatte steg.
Hent fram [kjerneregelen i 2.4](02-partials/04-chain-rule.md) før PDE 5.

Rediger kapittelinnledningene i `modules/felles/g2024/`. Etter endringer i
målingene kjører du `python scripts/check-felles.py` fra prosjektroten.
Kontroller også håndregningen og de viste tabellene mot Python.
