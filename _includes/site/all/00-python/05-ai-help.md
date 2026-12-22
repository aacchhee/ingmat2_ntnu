### Få et hint der du står fast

Prøv først selv. Velg **Sjekk** i en oppgave eller **Kjør koden** i et kodevindu. Hvis du står fast, kan du be om et hint med **Tilbakemelding**. På en liten skjerm kan knappen vises som en snakkeboble.

Du kan få hint direkte på siden med en personlig API-nøkkel fra NTNU. Nøkkelen gir nettleseren tilgang til språkmodellene på Idun. **Sjekk** og **Kjør koden** virker også uten nøkkel.

### 1. Skaff en nøkkel fra NTNU

Alle NTNU-studenter kan be om, få og bruke en personlig API-nøkkel. Tilgang til Idun krever at du er på NTNUs nettverk. **Er du hjemme, kobler du til NTNU med VPN** før du henter nøkkelen eller ber om et hint. La VPN være tilkoblet mens du arbeider.

- [Be om en personlig API-nøkkel](https://ai.hpc.ntnu.no/api-key) hos NTNU.
- [Les NTNUs veiledning om Idun og språkmodellene](https://www.hpc.ntnu.no/idun/documentation/ai-coding-assistant-and-large-language-models-llms-on-idun/#ib-toc-anchor-0) hvis du vil vite mer om tjenesten.

Hold nøkkelen hemmelig som et passord. Lim den bare inn i nøkkelfeltet for NTNU. Den skal aldri stå i koden, i et svarfelt eller på et skjermbilde du deler.

### 2. Koble til og velg modell

1. Åpne en oppgave eller [et kodevindu](#run). Velg tannhjulet ved **Tilbakemelding**. Finn **Innstillinger for KI**.
2. Velg **Direkte API** under **Modus**.
3. Skriv `https://llm.hpc.ntnu.no/v1` i **API-adresse**. Kontroller adressen før du limer inn nøkkelen i **Personlig API-nøkkel**.
4. Trykk **Hent modeller**. Da henter du en liste med navn. Modellene kjører hos NTNU.
5. Åpne lista med pilen ved **Modell** eller begynn å skrive et modellnavn. Velg en språkmodell for tekst. Du kan la **Modell for å lage oppgaver** stå tomt når du vil ha hint.
6. Velg **Denne fanen** under **Lagring** hvis du vil bruke nøkkelen til du lukker fanen. Bruk **Husk på denne enheten** bare på din egen maskin. Velg **Lagre innstillinger**.

Får du ingen liste? Sjekk at du er på NTNUs nettverk eller har VPN tilkoblet. Se etter `/v1` sist i adressen, kontroller nøkkelen og prøv **Hent modeller** på nytt.

#### Vil du heller bruke Claude?

Du kan også bruke Claude med en egen [API-nøkkel fra Anthropic](https://platform.claude.com/settings/keys). API-bruk koster penger og faktureres separat fra et eventuelt Claude-abonnement. Når du ber om et hint fra Claude, sendes oppgaven og forsøket ditt til Anthropic.

Velg **Direkte API** og åpne lista ved **API-adresse**. Velg **Claude (Anthropic)** før du limer inn nøkkelen fra Anthropic. Bruk NTNU-nøkkelen bare med Idun. Trykk **Hent modeller**, velg en Claude-modell under **Modell** og trykk **Lagre innstillinger**.

### 3. Bruk hintet

Gå tilbake til forsøket ditt og velg **Tilbakemelding**. Oppgaven, svaret eller koden din og eventuelle vedlegg sendes til tjenesten du valgte. Unngå personopplysninger. Les hintet, gjør én endring og sjekk på nytt. KI kan ta feil, så sammenlign rådet med regnestykket eller resultatet fra koden.

**Vil du prøve uten API-nøkkel?** Velg **Kopier instruksjon** under **Modus** og lagre innstillingene. Velg **Tilbakemelding** ved oppgaven, les gjennom instruksjonen og kopier den til en KI-chat du har tilgang til.
