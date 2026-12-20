### Samme start, en annen tidsfaktor

Bruk samme startprofil $g$ som for strengen. Hvilken bølge jevnes ut først i en stav, den korte eller den lange? Har du allerede gjort en forutsigelse om dette, kan du nå sjekke den mot kurvene nedenfor.

Vi holder endene ved samme temperatur $T_{\mathrm{ref}}$ og måler forskjellen $u=T-T_{\mathrm{ref}}$. En negativ verdi betyr at målepunktet er kaldere enn endene. Staven er ensartet, isolert langs sidene og uten varmekilder. Da gjelder **varmeligningen** $u_t=\kappa u_{xx}$. Den termiske diffusiviteten $\kappa$ er varmeledningstallet delt på varmekapasiteten per volumenhet. Har du sett varmeligningen skrevet med $c^2$ foran $u_{xx}$, er $\kappa=c^2$. Vi velger enheter slik at $\kappa=1$.

I likevekt er $u_t=0$, så $u_{xx}=0$ og temperaturprofilen er en rett linje. Uten isolasjon utveksler staven også varme med luften gjennom sidene. Da er likevektsprofilen som regel krum. Her er $u=0$ i begge ender, så i likevekt er $u=0$ overalt. På vei mot likevekt trenger vi bare én startbetingelse, $u(x,0)=g(x)$, fordi ligningen bare har én tidsderivert. For strengen med $u_{tt}$ måtte vi oppgi både utslag og fart ved start.

Vi skiller sted og tid ved å prøve $u_n(x,t)=\sin(n\pi x)G_n(t)$. Tidsfaktoren må oppfylle $G_n'=-(n\pi)^2G_n$. Med $G_n(0)=1$ får vi $G_n(t)=e^{-(n\pi)^2t}$.

```{.pyodide-python}
#| label: fourier-modes-rod-cooling
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 1, 401)
fig, ax = plt.subplots(figsize=(6, 3))
for t in [0, 0.02, 0.1]:
    kort = np.sin(4*np.pi*x)*np.exp(-16*np.pi**2*t)
    lang = -3*np.sin(np.pi*x)*np.exp(-np.pi**2*t)
    ax.plot(x, kort+lang, label=f"t = {t}")
ax.set(xlabel="Sted", ylabel="Temperaturforskjell")
ax.legend()
plt.show()
```

Den korte bølgen dempes raskest. I eksponenten står $n^2$. Det fjerde leddet dempes derfor til en bestemt andel på en sekstendedel av tiden det første bruker. I midten er $u(1/2,t)=-3e^{-\pi^2t}$. Her stiger temperaturforskjellen fra $-3$ mot null.

### Fra to ledd til mange

For en startprofil $g$ beregner vi $b_n=2\int_0^1 g(x)\sin(n\pi x)\,dx$. Bruk så
$$
u(x,t)=\sum_{n=1}^\infty b_n\sin(n\pi x)G_n(t).
$$

| Modell | $G_n(t)$ |
|:---|:---|
| Streng sluppet fra ro | $\cos(n\pi t)$ |
| Stav | $e^{-(n\pi)^2t}$ |

Med glatte startdata som passer til randbetingelsene, gir dette løsningene til de to problemene. Med $N$ ledd løser vi problemet for den tilsvarende avkortede startprofilen.

For $g(x)=x/2$ i det åpne intervallet gir delvis integrasjon $b_n=(-1)^{n+1}/(n\pi)$. Her nærmer startprofilen seg $1/2$ ved høyre ende, mens alle sinusleddene er null der. Vi får ingen kontinuerlig overgang i hjørnet $(1,0)$. Rekken beskriver startverdiene i det indre. For strengen må vi tolke løsningen med sprang som en generalisert løsning. I staven glattes spranget ut så snart $t>0$.

### Hvorfor svinger strengen videre?

Strengen har masse. Når den passerer likevekt, har den fart og fortsetter forbi. Denne tregheten gir leddet $u_{tt}$ i bølgeligningen, og $\cos(n\pi t)$ svinger fram og tilbake. Varme har ingen slik treghet. Den strømmer alltid fra varmt til kaldt, så $e^{-(n\pi)^2t}$ avtar uten å svinge. Modellen for strengen har ingen demping, så svingningene avtar ikke. En ekte streng taper energi til luften og gitarkroppen, men svinger hundrevis av ganger før tonen dør ut.

Tidsenhetene er også svært ulike. Grunntonen, $n=1$, har tidsfaktoren $\cos(\pi t)$ med periode 2. Er frekvensen 110 Hz, varer en periode $1/110$ s. Da er tidsenheten $1/220$ s, omtrent 4,5 ms. I staven er tidsenheten $L^2/\kappa$, der $L$ er lengden. For en kobberstav på 1 m med $\kappa\approx1{,}1$ cm²/s blir det omtrent 2,5 timer.
