### Hva er nok som begrunnelse?

Et **direkte bevis** starter med antakelsene og utleder konklusjonen. For eksempel er summen av to oddetall alltid partall. Skriv dem som $2a+1$ og $2b+1$, med $a,b\in\mathbb Z$. Summen er $2(a+b+1)$, altså to ganger et heltall. Hvorfor ville det være en begrensning å bruke samme $a$ begge steder?

### Hvor langt rekker en test?

Er $n^2+n+11$ et primtall for alle heltall $n\ge 0$? Et primtall er større enn 1 og har bare 1 og seg selv som positive divisorer. Prøv $n=10$ på papir. Hvorfor kan et søk som slutter ved 9 villede oss?

```{.pyodide-python}
#| label: discrete-proof-witness
for n in range(10):
    verdi = n*n + n + 11
    print(n, verdi)
```

Øk øvre grense med én. Et enkelt **moteksempel** avkrefter et universelt utsagn. Ingen endelig liste med treff dekker alle ikke-negative heltall.

::: {.reading-step title="Gå i dybden · Tre andre bevismetoder"}
**Tilfeller.** Hvorfor er $n(n+1)$ alltid partall? Er $n$ partall, er første faktor partall. Er $n$ oddetall, er den andre faktoren partall.

**Kontraposisjon.** Vi kan vise $p\to q$ ved å vise $\neg q\to\neg p$. Hvis $n$ er oddetall, er også $n^2$ oddetall, for $(2k+1)^2=2(2k^2+2k)+1$. Dermed må $n$ være partall hvis $n^2$ er partall.

**Motsigelse.** Anta at det finnes et største heltall $m$. Da er $m+1$ et enda større heltall. Antakelsen førte til en motsigelse.
:::
