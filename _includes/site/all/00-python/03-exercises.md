I automatisk vurderte kodeoppgaver betyr **Sjekk** at Python tester svaret ditt med flere verdier. **Shift + Enter** gjør det samme. Du kan rette svaret og prøve igjen. Bruk de nummererte rutene til å hoppe mellom oppgavene. En grønn rute viser at du klarte alle testene. Testene sjekker utvalgte eksempler. De kan godta riktige tall selv om du for eksempel leverer en liste der oppgaven ber om en NumPy-array. Sjekk derfor også framgangsmåten og typen på svaret. Du får også delpoeng. Hvis du klarer én av fire tester i en oppgave, får du 0,25 poeng.

I noen kapitler skal du også dra kort på plass. Les først om alle kortene skal brukes, eller om noen skal bli liggende igjen.

I kapitler med en egen oppgave i feilsøking bruker du **Kjør koden** (på små skjermer **Kjør**). Der undersøker du et program med en feil. Du kan kjøre det så ofte du vil uten å få en vurdering.

### Be om et hint

Se [Få KI-hjelp](#ai-help) for å hente en API-nøkkel fra NTNU og velge modell. Velg **Tilbakemelding** ved oppgaven hvis du står fast. I kodevinduet for feilsøking kan du bruke snakkeboblen. På et lite skjermbilde finner du flere valg under **•••**. **Sjekk** og **Kjør** fungerer også uten KI.

I **Basic python** får du gradvis mer hjelp. Først ser du på hva programmet skal gjøre. Deretter følger du ett eksempel, undersøker en bestemt del av koden og får til slutt en plan for å komme videre. Du kan kjøre eller sjekke koden mellom hintene. Etter det fjerde hintet fortsetter hjelpen på samme nivå. KI blir bedt om å la deg finne løsningen selv.

Tilbakemeldingen tar utgangspunkt i oppgaveteksten og koden som står i vinduet nå. Har du sjekket eller kjørt akkurat denne koden, kan resultatet også følge med. Du kan kopiere en forespørsel til en KI-tjeneste selv eller bruke en tjeneste du har valgt i innstillingene. Unngå personopplysninger i koden og utskriften.

### Slik gir en funksjon et svar

Linjen med `def` gir funksjonen et navn og forteller hvilke verdier den får. Bytt ut `pass` med koden din. Bruk `return` for å gi svaret tilbake. Her får funksjonen en liste med to tall og returnerer dem som et par, med det minste først.

```python
def sorter_par(tall):
    a = tall[0]
    b = tall[1]
    if a <= b:
        return (a, b)
    else:
        return (b, a)
```

Når du kaller `sorter_par([5, 2])`, er `tall[0]` lik 5 og `tall[1]` lik 2. Betingelsen `a <= b` er usann, så Python går til `else` og returnerer `(2, 5)`. Innrykket viser hvilke linjer som hører sammen.

### Gjenta en beregning

En `for`-løkke lar deg gjøre det samme for flere tall. Prøv å forutsi hva som skrives ut, og prøv så koden i en ny kodeblokk i fanen **Kjør Python-kode**.

```python
sum_tall = 0
for tall in range(1, 4):
    sum_tall = sum_tall + tall
    print(sum_tall)
```

`range(1, 4)` gir oss 1, 2 og 3. Vi stopper før 4. Først får vi $0+1=1$, så $1+2=3$ og til slutt $3+3=6$. Flytt `print(sum_tall)` helt ut til venstre. Hva ser du nå?
