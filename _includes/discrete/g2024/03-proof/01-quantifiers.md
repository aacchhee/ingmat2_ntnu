### Må vi beholde begge programmene?

Du har tre filer som vi kaller A, B og C. Program X åpner A og B. Program Y åpner B og C. Hvis noen ber deg åpne én fil om gangen, får du det alltid til. Men hvilket program ville du valgt hvis du måtte bestemme deg *før* du fikk vite hvilken fil du skulle åpne?

I tabellen har hver fil en rad og hvert program en kolonne. 1 betyr at programmet kan åpne filen, 0 at det ikke kan det. Se først langs radene. Har hver fil minst én ener? Se så nedover kolonnene. Har noen av programmene bare enere?

{{< include /_includes/discrete/g2024/03-proof/figure.html >}}

A kan åpnes med X, B med begge og C med Y. Det finnes altså et program for hver fil. Likevel mangler X støtte for C, og Y mangler støtte for A. Ingen av dem klarer alle tre alene. Trykk på **C · X** for å gi X støtte for C. Hvilket av de to svarene under tabellen endrer seg?

### To små ord i hver sin rekkefølge

Vi skriver $L(f,p)$ for «program $p$ kan lese fil $f$». Dette er et **predikat**. Når vi setter inn en bestemt fil og et bestemt program, får vi en påstand som kan være sann eller usann. For eksempel er $L(A,X)$ sann og $L(A,Y)$ usann.

Symbolene $\forall$ og $\exists$ kalles **kvantorer**. Les $\forall$ som «for alle» og $\exists$ som «det finnes minst én». Vi velger filen $f$ blant A, B og C og programmet $p$ blant X og Y.

$$
\forall f\,\exists p\,L(f,p)
$$

**For hver fil finnes det et program som kan lese den.** Her velger vi fil først. Vi kan velge et nytt program for hver rad.

$$
\exists p\,\forall f\,L(f,p)
$$

**Det finnes ett program som kan lese alle filene.** Her velger vi program først. Vi må holde oss i samme kolonne hele veien.

### Les løkkene innenfra

Vi starter med den opprinnelige tabellen. I `par` står alle parene av fil og program som virker. `any` gir ja hvis minst ett av svarene er sant. `all` krever at alle er sanne.

Følg den første `print`-linjen for filen C. Først prøver `any` X, så Y. Y kan lese filen, så vi har et ja for C. Den ytre `all` trenger et slikt ja for hver fil. På neste linje spør vi i stedet om ett program får ja på alle filer.

Hva venter du at de to linjene skriver ut? Kjør koden og legg så til `("C", "X")` i `par`. Sammenlign med det du så i tabellen.

```{.pyodide-python}
#| label: discrete-proof-readers
filer = ["A", "B", "C"]
programmer = ["X", "Y"]
par = {("A", "X"), ("B", "X"), ("B", "Y"), ("C", "Y")}

def leser(f, p):
    return (f, p) in par

print(all(any(leser(f, p) for p in programmer) for f in filer))
print(any(all(leser(f, p) for f in filer) for p in programmer))
```

::: {.reading-step title="Gå i dybden · Kan begge rommene bestilles samtidig?"}
To møterom kan bestilles klokka 9, 10 eller 11. For det første rommet viser kalenderen `[0, 1, 0]`. For det andre viser den `[1, 0, 1]`. Her betyr 1 at rommet er ledig.

Trenger vi en tid for hvert rom, kan vi ta det første klokka 10 og det andre klokka 9. Begge rader har minst én ener.

Skal møtene gå samtidig, må vi sjekke én tid om gangen. Klokka 9 er første rom opptatt. Klokka 10 er andre rom opptatt. Klokka 11 er første rom opptatt igjen. Vi har brukt opp alle tidene uten å finne en felles tid.

Hvis møtet i andre rom klokka 10 avlyses, blir den midterste kolonnen 11. Nå har vi en felles tid. Vi hadde allerede en tid for hvert rom, så det første svaret er uendret.
:::
