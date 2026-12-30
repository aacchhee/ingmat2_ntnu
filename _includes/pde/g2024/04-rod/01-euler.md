### Fra tre temperaturer til én ny

Vi leser av 60, 20 og 20 °C fra venstre mot høyre. Vi skal anslå temperaturen i midten ett sekund senere. Den ene naboen er 40 grader varmere. Den andre er like varm. I denne beregningen tar vi med en firedel av hver forskjell.

$$
20+\tfrac{1}{4}(40+0)=30\,{}^\circ\mathrm{C}.
$$

Der har vi 30-tallet fra [den første tabellen](pde-01-readings.qmd#space-time). Hadde begge naboene holdt 20 °C, ville begge forskjellene vært null. Men hvor kommer firedelen fra?

### Hvor mye skal naboene telle?

Vi bruker [varmeligningen](pde-01-readings.qmd#verification) $u_t=\kappa u_{xx}$. En temperatur som nå er $M$ og endrer seg med $u_t$ grader per sekund, vil etter en kort tid $\Delta t$ være omtrent $M+\Delta t\,u_t$. Vi bruker stigningen ved starten av steget. Dette kalles **eksplisitt Euler** fordi vi kan regne ut det nye tallet direkte fra det vi allerede kjenner.

Vi leser tre temperaturer fra samme rad. Vi kaller dem $V$ til venstre, $M$ i midten og $H$ til høyre. Avstanden mellom naboene er $h$. Tiden fram til neste rad er $\Delta t$. Bruk en foroverdifferanse i tid og en sentral differanse i rom.

$$
\frac{M_{\text{ny}}-M}{\Delta t}
=\kappa\frac{V-2M+H}{h^2}.
$$

På høyre side kjenner vi igjen [anslaget for den andrederiverte](pde-02-grid.qmd#second-derivative). Gang med $\Delta t$ og samle tallene som er like for alle punktene, i én vekt $r$.

$$
\begin{aligned}
r&=\frac{\kappa\Delta t}{h^2},\\
M_{\text{ny}}&=M+r(V-2M+H).
\end{aligned}
$$

Vi velger $\kappa=0{,}25$ cm²/s, $h=1$ cm og $\Delta t=1$ s. Da er $r=0{,}25$. Skriv $V-2M+H$ som $(V-M)+(H-M)$. Ser du igjen de to forskjellene fra starten?

### Hvordan finner vi de tre tallene?

Vi nummererer stedene med $i$ og tidspunktene med $j$. Temperaturen ved $x_i=ih$ og $t_j=j\Delta t$ skriver vi $u_i^j$. Tallet oppe teller tidssteg. Her er det altså en indeks, ingen potens. På samme rad har vi

$$
V=u_{i-1}^j,\quad M=u_i^j,\quad H=u_{i+1}^j.
$$

Når vi har regnet ut $M_{\text{ny}}$, legger vi svaret på neste rad, i $u_i^{j+1}$. Hva skjer med temperaturen midt på den 4 cm lange staven i det første steget? Se på hvilke naboer den har **før** vi begynner å regne.

### Gjenskap tabellen fra kapittel 1

Vi holder endene på 60 og 20 grader. `gammel.copy()` lager en egen liste til de nye temperaturene. Bare de tre indre verdiene i kopien skal endres. `range(1, 4)` gir plassene 1, 2 og 3.

```{.pyodide-python}
#| label: pde-rod-euler-table
gammel = [60, 20, 20, 20, 20]
r = 0.25
print("Start:", gammel)
for steg in [1, 2]:
    ny_rad = gammel.copy()
    for i in range(1, 4):
        V = gammel[i-1]
        M = gammel[i]
        H = gammel[i+1]
        ny_rad[i] = M + r*(V-2*M+H)
    gammel = ny_rad
    print("Etter", steg, "sekund:", gammel)
```

Etter ett sekund viser midten fremdeles 20 °C. Begge naboene holdt 20 °C ved start. Etter to sekunder skal du få samme rad som i [kapittel 1](pde-01-readings.qmd). Sjekk spesielt temperaturen midt på staven. Naboen til venstre var 30 grader ved begynnelsen av steget, så vi får $20+0{,}25\cdot10=22{,}5$ grader. Hadde vi brukt den nye verdien 35, ville vi blandet verdier fra to ulike tider.

::: {.reading-step title="Gå i dybden · Spiller det noen rolle hvilken ende vi begynner i?"}
På en stav leser vi av 20, 60, 60 og 20 °C fra venstre mot høyre. Endene holdes på 20 °C. Vi bruker vekten $r=0{,}25$. De to punktene i midten har det helt likt, bare speilvendt. Bør det ene bli kaldere enn det andre?

Se på det første 60-tallet. Naboen til venstre er 40 grader kaldere. Naboen til høyre er like varm. Temperaturen synker derfor med $0{,}25\cdot40=10$ grader. Bruker vi den gamle raden for begge punktene, blir begge **50 °C**.

Tenk deg at vi skriver 50 rett over det første 60-tallet. Når vi kommer til det neste, er naboene plutselig 10 og 40 grader kaldere. Vi trekker fra $0{,}25\cdot(10+40)=12{,}5$ grader og får **47,5 °C**.

Begynner vi fra høyre, blir punktet til venstre kaldest. Regnerekkefølgen har skapt en forskjell på 2,5 grader. Derfor skriver vi svarene i en ny rad.
:::

Bytt ut `[1, 2]` med `range(1, 61)` og følg staven i ett minutt. Bruk [regelen uten varmekilde](pde-02-grid.qmd#poisson). Tegn en rett linje mellom 60 og 20 °C. Hvilke tre indre temperaturer bør vi nærme oss?

Med så store steg er tabellen bare et grovt anslag. Den nøyaktige løsningen gir omtrent 26 °C ved 1 cm etter 1 s og 33 °C etter 2 s. Den nøyaktige temperaturen stiger også litt overalt inne i staven med en gang. Med Euler kommer varmen bare ett punkt lenger for hvert steg.
