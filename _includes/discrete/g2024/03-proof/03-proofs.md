### Når er vi ferdige med å sjekke?

Når en påstand gjelder fire filformater, kan vi sjekke alle fire. Hva om den gjelder alle oddetall? Da blir vi aldri ferdige hvis vi prøver ett og ett.

Tenk deg at du legger sammen to oddetall. Både $3+5$ og $7+7$ gir partall. Kan du være sikker på at det alltid går slik? Et **bevis** må forklare hvorfor påstanden holder for alle tallene den gjelder.

I et **direkte bevis** begynner vi med det vi vet og regner oss fram til det vi vil vise. Et oddetall er én mer enn det dobbelte av et heltall. Vi kan derfor skrive de to oddetallene som $2a+1$ og $2b+1$, der $a$ og $b$ er heltall. To bokstaver lar oss velge tallene uavhengig av hverandre.

$$
\begin{aligned}
(2a+1)+(2b+1)&=2a+2b+2\\
&=2(a+b+1).
\end{aligned}
$$

Tallet i parentesen er et heltall. Summen er altså to ganger et heltall, som er akkurat det vi mener med et partall. Hvor mye av påstanden ville vi ha vist hvis vi hadde brukt $a$ begge steder?

### Én feil er nok

En venn foreslår at $n^2+n+11$ er et primtall for alle heltall $n\ge 0$. Et **primtall** er et heltall større enn 1 med akkurat to positive divisorer. Det betyr at de eneste positive heltallene som går opp i tallet uten rest, er 1 og tallet selv.

For $n=0$ får vi 11, og for $n=1$ får vi 13. Hva får du for $n=10$? Regn det ut før du kjører koden. Kommer dette tallet med i utskriften?

```{.pyodide-python}
#| label: discrete-proof-witness
for n in range(10):
    verdi = n*n + n + 11
    print(n, verdi)
```

`range(10)` stopper ved 9. Bytt til `range(11)`. Nå får vi også $10^2+10+11=121=11\cdot11$. Tallet 121 er delelig med 11, så det er ikke et primtall. Vi har funnet et **moteksempel**, altså en verdi av $n$ som gjør påstanden usann. Ett slikt tilfelle er nok. At alle de ti første verdiene var primtall, hjelper ikke.

I en [sannhetstabell](discrete-02-logic.qmd#truth) med tre utsagn kan vi undersøke alle åtte rader. Her finnes det uendelig mange heltall å prøve. Uansett hvor lang utskrift vi får, gjenstår det flere tall.

### Hvordan kommer jeg i gang med et bevis?

Noen ganger er det enklere å dele problemet i tilfeller. Andre ganger hjelper det å spørre hva som måtte vært sant hvis påstanden var feil. Her kan du følge tre slike bevis.

::: {.reading-step title="Gå i dybden · To heltall etter hverandre"}
Vi vil vise at $n(n+1)$ er partall for alle heltall $n$. I et **bevis ved tilfeller** må mulighetene våre til sammen dekke alle verdier av $n$. Vi deler inn i partall og oddetall og lar $k$ være et heltall.

- Hvis $n=2k$, er produktet $2k(2k+1)=2[k(2k+1)]$.
- Hvis $n=2k+1$, er neste tall $2k+2=2(k+1)$. Produktet blir $2[(2k+1)(k+1)]$.

Hvert heltall er enten partall eller oddetall. I begge tilfeller fikk vi to ganger et heltall. Det er derfor produktet alltid er et partall.
:::

::: {.reading-step title="Gå i dybden · Hvis kvadratet er partall"}
Vi vil vise at hvis kvadratet av et heltall er et partall, må tallet selv være et partall. Det kan være lettere å undersøke hva som skjer hvis tallet er et oddetall. Er kvadratet da alltid et oddetall?

Kall «$n^2$ er partall» for $p$ og «$n$ er partall» for $q$. I et bevis ved **kontraposisjon** viser vi «hvis $p$, så $q$» ($p\to q$) ved å vise «hvis ikke $q$, så ikke $p$» ($\neg q\to\neg p$). Begge påstandene blir brutt bare når $p$ er sann og $q$ er usann.

Anta at $n$ er et oddetall, og skriv $n=2k+1$ for et heltall $k$. Da får vi

$$
n^2=4k^2+4k+1=2(2k^2+2k)+1.
$$

Det er én mer enn et partall. Dermed kan ingen oddetall ha et partall som kvadrat. Så hvis kvadratet er partall, må tallet selv være partall.
:::

::: {.reading-step title="Gå i dybden · Finnes det et største heltall?"}
Vi vil vise at det ikke finnes noe største heltall. I et **motsigelsesbevis** antar vi først det motsatte av det vi vil vise. Kall det største heltallet $m$. Da må alle heltall være mindre enn eller lik $m$.

Legg til 1. Tallet $m+1$ er også et heltall, så vi må ha $m+1\le m$. Men $m+1>m$. De to ulikhetene kan ikke begge stemme. Derfor må antakelsen om et største heltall være feil.
:::
