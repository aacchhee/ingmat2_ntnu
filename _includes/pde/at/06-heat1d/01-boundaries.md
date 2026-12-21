### Varmeledning i en stav

Hva skjer med temperaturen i en varm stav når vi holder begge endene på null grader? Vi kaller temperaturen i punktet $x$ ved tiden $t$ for $u(x,t)$. Den oppfyller varmeligningen

$$
u_t = c^2 u_{xx} - f.
$$

Her er $c^2>0$ diffusjonskoeffisienten for varme. For et homogent materiale med konstante egenskaper er den lik varmeledningstallet delt på varmekapasiteten per volumenhet. Måler vi lengde i meter og tid i sekunder, har $c^2$ enhet $\mathrm{m}^2/\mathrm{s}$. For kobber er $c^2\approx 1{,}2\cdot 10^{-4}\,\mathrm{m}^2/\mathrm{s}$. I eksemplene velger vi enheter slik at staven har lengde 1 og $c=1$. For en kobberstav på 1 m svarer $t=0{,}1$ da til omtrent et kvarter.

Vi har valgt fortegnet slik at et positivt $f$ trekker varme ut av staven. I flere romdimensjoner erstatter vi $u_{xx}$ med $\Delta u$.

Når temperaturen har nådd en likevektstilstand, er $u_t=0$. Med et tidsuavhengig $f$ får vi da Poissonligningen $c^2\Delta u=f$.

### Temperatur og varmestrøm ved endene

Vi kan for eksempel oppgi temperaturen i hver ende (Dirichletbetingelser) eller den deriverte i retning ut av staven (Neumannbetingelser). Varmestrømmen ut av staven er proporsjonal med den negative utadrettede deriverte. I en isolert ende er den deriverte lik null.

I tillegg trenger vi en initialbetingelse $u(x,0)=g(x)$. Den forteller oss hvordan temperaturen er fordelt i staven når vi starter.

Gå til [6.2 Fra rom til tid](#space-to-time) for å regne på en stav med to endepunkter. Du kan lese om varmekjernen senere.

### Fordypning utenfor pensum – analytiske løsninger

Tenk deg nå at staven strekker seg uendelig langt i begge retninger. Da har vi ingen endepunkter å sette randbetingelser i. For å løse initialverdiproblemet

$$
u_t = c^2 u_{xx} - f(x,t), \qquad x\in\mathbb R,\quad t>0,\qquad u(x,0)=g(x),
$$

bruker vi *varmekjernen*

$$
G(z,\tau)=\frac{1}{\sqrt{4\pi c^2\tau}}
\exp\left(-\frac{z^2}{4c^2\tau}\right),\qquad \tau>0.
$$

For tilstrekkelig regulære og begrensede data er løsningen

$$
\begin{aligned}
u(x,t) ={}& \int_{-\infty}^{\infty}G(x-y,t)g(y)\,dy\\
&-\int_0^t\int_{-\infty}^{\infty}G(x-y,t-s)f(y,s)\,dy\,ds.
\end{aligned}
$$

Legg merke til at et bidrag ved tiden $s$ har fått spre seg i tiden $t-s$.

La oss sette $c=1$ og $f=0$. Vi varmer opp et lite stykke av staven slik at

$$
g(x) =
\begin{cases}
1 & |x|\leq 1,\\
0 & |x|>1.
\end{cases}
$$

Da står vi igjen med integralet

$$
u(x,t) = \frac{1}{\sqrt{4\pi t}}\int_{-1}^{1} e^{-\frac{(x-y)^2}{4t}}\,dy.
$$

Vi kan regne det ut numerisk. Vi kan også finne et analytisk uttrykk ved å sette $z=(y-x)/(2\sqrt{t})$. Funksjonen $e^{-z^2}$ har ingen elementær antiderivert, så vi bruker *feilfunksjonen* $\operatorname{erf}(a)=\frac{2}{\sqrt{\pi}}\int_0^a e^{-z^2}\,dz$. Det gir

$$
u(x,t)=\frac12\left[
\operatorname{erf}\left(\frac{1-x}{2\sqrt{t}}\right)
+\operatorname{erf}\left(\frac{1+x}{2\sqrt{t}}\right)
\right].
$$

Når $t$ går mot null ovenfra, går $u(x,t)$ mot $g(x)$ i alle punkter der $g$ er kontinuerlig. I sprangpunktene $x=\pm1$ får vi middelverdien $1/2$.

**Oppgave**

La $x=2$. Forklar hvorfor

$$
u(2,t) = \frac{1}{\sqrt{4\pi t}}\int_{-1}^{1}e^{-\frac{(2-y)^2}{4t}}\,dy
$$

er positiv for alle $t>0$, selv om $u(2,0)=0$.

Det oppvarmede stykket påvirker altså temperaturen i $x=2$ uansett hvor kort tid som har gått. I denne modellen sprer informasjonen seg uendelig fort!

Vi vender tilbake til [staven med to endepunkter i 6.2](#space-to-time).
