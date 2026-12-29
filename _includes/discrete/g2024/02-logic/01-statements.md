### Finn én rad som avslører feilen

En rapport trenger minst én godkjenning ($p$ eller $q$). En sperre $s$ skal alltid stoppe den. Hvert **utsagn** er sant (1) eller usant (0).

$$
\begin{aligned}
\text{Krav } K &= (p\lor q)\land\neg s\\
\text{System } F &= p\lor(q\land\neg s)
\end{aligned}
$$

Les $\lor$ som «eller», $\land$ som «og» og $\neg$ som «ikke». Prøv 101 på papir før du endrer bitene i sannhetstabellen.

{{< include /_includes/discrete/g2024/02-logic/figure.html >}}

Når kan rapporten slippe gjennom sperren? Bytt om verdiene til `p` og `q` og forutsi begge svarene.

```{.pyodide-python}
#| label: discrete-logic-one-row
p, q, s = True, False, True
print("Krav", (p or q) and not s)
print("System", p or (q and not s))
```

**Til prosjektet.** Skriv én regel med ord. Velg ett tilfelle som skal godtas og ett som skal avvises. Sammenlign forventet og faktisk svar før dere endrer regelen.
