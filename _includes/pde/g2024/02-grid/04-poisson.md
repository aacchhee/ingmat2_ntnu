### Når endene er kjent

En 4 cm lang stav får tilført varme langs hele lengden. Den venstre enden holdes på 20 °C, den høyre på 24 °C. Etter lang tid blir temperaturen konstant i tid. Den kan fortsatt variere med stedet.

Med en varmekilde får vi et ekstra ledd i [energibalansen](pde-01-readings.qmd#heat-flow). I likevekt må tilført varme per lengdeenhet oppveies av varmen som strømmer ut. Deler vi på varmeledningsfaktoren $K$, får vi **Poissons ligning i én dimensjon**,

$$
-u''(x)=q(x).
$$

Her er $q$ tilført effekt per lengdeenhet delt på $K$. Enheten er °C/cm². En positiv kilde gir negativ andrederivert. Temperaturen kan da få en topp inne i staven.

Bruk $h=1$ cm og $q=2$ overalt. Vi kaller den ukjente temperaturen i punkt $x_i=ih$ for $u_i$. Med [andre differanser](#second-derivative) får vi

$$
-u_{i-1}+2u_i-u_{i+1}=h^2q_i.
$$

Her er $q_i=q(x_i)$. For $i=1$ er $u_0=20$ kjent. Flytter vi den over på høyre side, får vi $2u_1-u_2=2+20$. Gjør det samme ved høyre ende. Da blir de tre ligningene

$$
\begin{aligned}
 2u_1-u_2&=22,\\
 -u_1+2u_2-u_3&=2,\\
 -u_2+2u_3&=26.
\end{aligned}
$$

### Én linje i koden for hver ligning

Vi skriver koeffisientene i rekkefølgen $u_1,u_2,u_3$. I første ligning er det ikke noe ledd med $u_3$, så den første raden blir `[2, -1, 0]`. Samlingen av rader kalles en **matrise**. Vi skriver systemet kort som $A\mathbf u=\mathbf b$. Python løser alle ligningene samtidig med `np.linalg.solve`.

```{.pyodide-python}
#| label: pde-grid-poisson-system
import numpy as np

A = [[ 2, -1,  0],
     [-1,  2, -1],
     [ 0, -1,  2]]
q = 2
b = [20+q, q, 24+q]
u = np.linalg.solve(A, b)
print("Indre temperaturer:", u)
print("Venstre side i første ligning:", 2*u[0]-u[1])
```

Vi får 24, 26 og 26 grader. Første ukjente $u_1$ ligger i `u[0]` fordi endepunktene ikke er med i listen over ukjente.

Prøv nå `q = 0`. Tegn en rett linje mellom endeverdiene på papir før du kjører. Hvorfor må de tre nye tallene ligge på den linjen? Hva må du endre i koden hvis bare venstre ende får ny temperatur?
