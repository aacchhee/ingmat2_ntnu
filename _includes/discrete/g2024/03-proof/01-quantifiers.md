### Hvem kan lese hva?

Filene er $A,B,C$. Programmene er $X,Y$. Predikatet $L(f,p)$ betyr at program $p$ kan lese fil $f$. En ener i tabellen betyr ja.

- $\forall f\,\exists p\, L(f,p)$ betyr at hver fil har en leser. Finn én ener i hver rad.
- $\exists p\,\forall f\, L(f,p)$ betyr at én leser virker for alle. Finnes det en kolonne med bare enere?

{{< include /_includes/discrete/g2024/03-proof/figure.html >}}

`any` betyr «minst én» og `all` betyr «alle». Følg én rad først. For `B` gir `leser("B", "X")` sann. Da har `any` funnet et vitne og kan stoppe. Ytre `all` må fortsatt sjekke de andre radene. Forutsi begge svarene. Legg så til paret `("C", "X")`.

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

**Til prosjektet.** Skriv tilstandene som rader og mulige handlinger som kolonner. Finn en lovlig handling per rad, eller vis én rad uten valg. Finnes det en handling som virker overalt?
