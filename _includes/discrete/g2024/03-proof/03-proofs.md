### Hva er nok som begrunnelse?

Et **direkte bevis** starter med antakelsene og utleder konklusjonen. For eksempel er summen av to oddetall alltid partall. Skriv dem som $2a+1$ og $2b+1$, med $a,b\in\mathbb Z$. Summen er $2(a+b+1)$, altså to ganger et heltall. Hvorfor ville det være en begrensning å bruke samme $a$ begge steder?

**Tilfeller.** Vis at $n(n+1)$ er partall for alle heltall. Er $n$ partall, gir første faktor en faktor 2. Er $n$ oddetall, gir $n+1$ en faktor 2. Tilfellene dekker alle heltall.

**Kontraposisjon.** For å vise $p\to q$ kan vi vise $\neg q\to\neg p$. Anta at vi vil vise at hvis $n^2$ er partall, så er $n$ partall. Er $n=2k+1$, blir $n^2=2(2k^2+2k)+1$ oddetall. Dette beviser den kontrapositive påstanden og dermed den opprinnelige.

**Motsigelse.** Anta det motsatte av det du vil bevise. Hvis det fantes et største heltall $m$, ville heltallet $m+1$ være større enn det største. Motsigelsen viser at et største heltall ikke finnes.

### Hvor langt rekker en test?

Er $n^2+n+11$ et primtall for alle heltall $n\ge 0$? Et primtall er større enn 1 og har bare 1 og seg selv som positive divisorer. Prøv $n=10$ på papir. Hvorfor kan et søk som slutter ved 9 villede oss?

```{.pyodide-python}
#| label: discrete-proof-witness
for n in range(10):
    verdi = n*n + n + 11
    print(n, verdi)
```

Øk øvre grense med én. Et enkelt **moteksempel** avkrefter et universelt utsagn. Ingen endelig liste med treff dekker alle ikke-negative heltall.

::: {.reading-step title="Gå i dybden · Induksjon og en invariant"}
For å bevise en påstand for alle $n\ge 0$, vis den først for 0. Anta så at den gjelder for et vilkårlig $k\ge 0$ og utled den for $k+1$. Da følger den for alle slike $n$.

I formatmodellen uten pil mellom gruppene er startformatet $A$ i $\{A,B\}$. Er vi i mengden etter $k$ steg, går hver mulig neste pil til samme mengde. Dette er induksjonssteget. Formuler selv en tilsvarende påstand for start i $C$.
:::
