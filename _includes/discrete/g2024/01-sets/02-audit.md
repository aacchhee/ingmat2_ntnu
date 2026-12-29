### Når har et avslag forrang?

En sprekk skal alltid stoppe en plate. Vi har fortsatt $A=\{1,2,3,4\}$ og $B=\{3,4,5,6\}$. Skadekontrollen gir $C=\{2,4,7\}$. Hvilke plater får både en godkjenning og et avslag? Tegn inn en tredje sirkel. Velg én plate som ligger i alle tre.

Kravet gir mengden $K=(A\cup B)\setminus C$. Systemet bruker derimot $F=A\cup(B\setminus C)$. Følg plate 2 gjennom begge uttrykkene. Den er med i $A$ og tas derfor med i $F$ uansett skade. Har alle avvik samme forklaring?

Før du kjører, lag to lister på papir. $F\setminus K$ viser feilaktige godkjenninger og $K\setminus F$ viser feilaktige avslag. `|` betyr union i Python.

```{.pyodide-python}
#| label: discrete-sets-compare
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
C = {2, 4, 7}
krav = (A | B) - C
faktisk = A | (B - C)
print("Slapp gjennom", sorted(faktisk - krav))
print("Stoppet", sorted(krav - faktisk))
print("Alle avvik", sorted(faktisk ^ krav))
```

Flytt én parentesgruppe i `faktisk`. Behold alle prøveresultatene. Forklar en medelev hvorfor avviksmengden nå er tom. Legg 6 til i $C$ og kontroller på nytt. Hvilken kontrolliste måtte et nytt skadet nummer stå på for å avsløre den opprinnelige feilen?

::: {.reading-step title="Gå i dybden · Like mange kan skjule en feil"}
Bytt ut `faktisk` med `{1, 2, 5, 6}`. Sammenlign antall, så innhold. Vis at to ulike endelige mengder med samme antall elementer alltid har minst to elementer i den symmetriske differansen.
:::
