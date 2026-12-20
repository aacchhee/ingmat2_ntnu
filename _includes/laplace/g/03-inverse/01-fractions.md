### Derivert og integral i samme ligning

Vi skal finne en funksjon $y$ med $y(0)=0$ som oppfyller

$$
y'(t)+2y(t)+\int_0^t y(\tau)\,d\tau=1.
$$

Ligningen beskriver for eksempel strømmen $y$ i ampere når en kilde på 1 V kobles inn ved $t=0$ i en seriekrets med $L=1$ H, $R=2\,\Omega$ og en uladet kondensator med $C=1$ F.

Skriv $Y=\mathcal L\{y\}$. Den deriverte gir $sY$ fordi startverdien er null. Integralet gir $Y/s$, og konstanten på høyre side gir $1/s$. Nå står alle ledd med $Y$ på samme side.

$$
\begin{aligned}
(s+2+1/s)Y&=1/s,\\
(s^2+2s+1)Y&=1,\\
Y(s)&=\frac{1}{(s+1)^2}.
\end{aligned}
$$

Les [tabellen](laplace-01-transform.qmd#pairs) fra høyre mot venstre. Raden med $t^n e^{-at}$ passer med $n=1$ og $a=1$. Dermed er $y(t)=t e^{-t}$. Vi skriver $y=\mathcal L^{-1}\{Y\}$. For kontinuerlige løsninger bestemmer transformen tidsfunksjonen entydig. I et hopp må vi i tillegg velge verdien i selve punktet.

### Prøv løsningen i den opprinnelige ligningen

Den deriverte er $(1-t)e^{-t}$ og integralet er $1-(t+1)e^{-t}$. Samler vi leddene med $e^{-t}$, står det $1-t+2t-(t+1)=0$ foran eksponentialfunksjonen. Da er høyre side 1 som ønsket, og $y(0)=0$.

Endre `a` i koden. Hvilken del av kontrollen oppdager at du har endret løsningen? Her er $a>0$, og integralet av $t e^{-at}$ er regnet ut fra 0 til $t$.

```{.pyodide-python}
#| label: laplace-inverse-solution-check
import numpy as np
import matplotlib.pyplot as plt

a = 1
t = np.linspace(0, 6, 301)
y = t*np.exp(-a*t)
dy = (1-a*t)*np.exp(-a*t)
integral = (1-(1+a*t)*np.exp(-a*t))/a**2
avvik = dy + 2*y + integral - 1
print("Startverdi:", y[0])
print("Største absolutte avvik:", np.max(np.abs(avvik)))
fig, ax = plt.subplots()
ax.plot(t, y, label="Forslag til løsning")
ax.plot(t, avvik, label="Venstre side minus høyre side")
ax.set(xlabel="Tid (s)", ylabel="Funksjonsverdi")
ax.legend()
plt.show()
```
