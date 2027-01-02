### Kan en stav bli kaldere enn begge endene?

Vi skriver samme oppdatering på en annen måte,

$$
M_{\text{ny}}=r(V+H)+(1-2r)M.
$$

De tre vektene summerer seg til 1. Når $0\leq r\leq 1/2$, er alle vektene ikke-negative. Da ligger den nye verdien alltid mellom den laveste og den høyeste av de tre gamle. Dette er en trygg regel for tidssteget med vår metode i én romretning.

Hva kan skje med små avvik? Tenk deg at annenhver verdi er $\varepsilon$ for høy og annenhver $\varepsilon$ for lav. Ved et indre punkt med avvik $+\varepsilon$ og to naboer med $-\varepsilon$ blir avviket etter ett steg

$$
\begin{gathered}
-2r\varepsilon+(1-2r)\varepsilon\\
=(1-4r)\varepsilon.
\end{gathered}
$$

For $r>1/2$ er $|1-4r|>1$. I et langt, vekslende mønster kan små feil dermed vokse og skifte fortegn fra steg til steg. Det er en grunn til at vi undersøker **stabilitet** før vi stoler på en beregning. Ved $r=1/2$ blir dette mønsteret ikke dempet i det indre.

::: {.reading-step title="Gå i dybden · Når blir en topp til en dal?"}
La $V=H=10$ °C og $M=50$ °C. Da er $V-2M+H=10-100+10=-80$ °C.

- Med $r=0{,}25$ får vi $50-0{,}25\cdot80=30$ °C.
- Med $r=0{,}6$ får vi $50-48=2$ °C. Midten blir kaldere enn begge naboene i ett steg. Det er et faresignal.

Hva hvis vi halverer $h$ og vil beholde $r=0{,}25$? Siden $r=\kappa\Delta t/h^2$, må vi dele tidssteget på fire. Ti steg på 2 s og 40 steg på 0,5 s følger begge staven i 20 s.
:::

### Test grensen

Bruk $h=1$ cm og $\kappa=0{,}25$ cm²/s. Prøv `dt` lik 1, 2 og 3 sekunder. Se spesielt på vekten i midten.

```{.pyodide-python}
#| label: pde-rod-stability-limit
dt = 1
r = 0.25*dt
V, M, H = 20, 80, 20
print("Vekter:", r, 1-2*r, r)
print("Ny temperatur:", r*V + (1-2*r)*M + r*H)
```

Med tre sekunder blir vekten i midten negativ. Vi får $-10$ grader ved første steg. Det er en feil i den numeriske beregningen. Det finnes ingen kjølekilde som kan forklare denne temperaturen.

For å holde $r\leq 1/2$ må $\Delta t\leq h^2/(2\kappa)$. Hvis vi halverer avstanden mellom punktene, blir det største trygge tidssteget en firedel så stort. Derfor kan et finere gitter også bety mange flere steg i tid.

I **implisitt Euler** bruker vi $V_{\text{ny}}-2M_{\text{ny}}+H_{\text{ny}}$ i stedet for $V-2M+H$. Da må vi løse et ligningssystem i hvert steg, slik vi gjorde i uke 2 og 3. Til gjengjeld har metoden ingen slik grense for tidssteget, men store steg gir fortsatt store feil.
