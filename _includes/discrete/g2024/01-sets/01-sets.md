### Plasser én plate

Åtte plater har nummer 1 til 8. Mengdene $A$ og $B$ viser hvilke som besto henholdsvis målprøven og belastningsprøven.

$$
A=\{1,2,3,4\},\qquad B=\{3,4,5,6\}.
$$

Plasser 3 og 8 i et Venn-diagram. **Snittet** $A\cap B$ inneholder dem som besto begge. Hvilke besto bare én?

{{< include /_includes/discrete/g2024/01-sets/figure.html >}}

Forutsi utskriften. `in` sjekker medlemskap, `len` teller, `&` gir snittet og `^` gir dem som er i nøyaktig én mengde.

```{.pyodide-python}
#| label: discrete-sets-lists
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print(3 in A, len(A))
print(sorted(A & B), sorted(A ^ B))
```

**Til prosjektet.** Velg to egenskaper. Beskriv ett tilfelle med to biter, 1 for ja og 0 for nei. Finn et annet tilfelle som gruppa vil avvise. Hvordan skiller dere dem?
