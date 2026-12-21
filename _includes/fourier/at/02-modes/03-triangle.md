### Del integralet ved knekken

Tenk deg en streng som er trukket opp en fjerdedel av veien fra venstre ende. På intervallet $[0,\pi]$ har den formen

$$
f(x)=
\begin{cases}
x & 0\le x\le\pi/4,\\
(\pi-x)/3 & \pi/4<x\le\pi.
\end{cases}
$$

Begge uttrykk gir $\pi/4$ ved knekken. Høyden er sterkt overdrevet, slik at formen blir lett å se. Kurven er null i begge ender, så vi prøver en sinusrekke. Her er $a=\pi$ og $k_n=n$. Sett $p=\pi/4$.

Vi bruker delvis integrasjon. Når vi summerer de to stykkene, opphever grenseleddene $-f(x)\cos(nx)/n$ hverandre ved $p$. Igjen står to integraler med stigningstallene 1 og $-1/3$.

$$
\begin{aligned}
I_1&=\int_0^p\cos(nx)\,dx=\frac{\sin(np)}n,\\
I_2&=\int_p^\pi\cos(nx)\,dx=-\frac{\sin(np)}n.
\end{aligned}
$$

Vi setter inn de to bidragene og bruker $p=\pi/4$.

$$
\begin{aligned}
b_n&=\frac2{\pi n}(I_1-I_2/3)\\
&=\frac{8}{3\pi n^2}\sin\left(\frac{n\pi}4\right).
\end{aligned}
$$

### Finn leddene som mangler

```{.pyodide-python}
#| label: fourier-modes-triangle-series
import numpy as np
import matplotlib.pyplot as plt

N = 8
x = np.linspace(0, np.pi, 401)
s = np.zeros_like(x)
for n in range(1, N+1):
    b = 8*np.sin(n*np.pi/4)/(3*np.pi*n**2)
    s = s + b*np.sin(n*x)
    print(n, round(b, 4))

fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(x, np.minimum(x, (np.pi-x)/3), "--", label="Streng")
ax.plot(x, s, label="Sinusrekke")
ax.set(xlabel="Posisjon", ylabel="Høyde")
ax.legend()
plt.show()
```

Hvert fjerde ledd forsvinner fordi sinusfaktoren er null. For $n=8$ står det `-0.0`. Tallet `np.pi` er litt mindre enn $\pi$, så sinusfaktoren blir omtrent $-2{,}4\cdot10^{-16}$ i stedet for null. Etter avrundingen står bare fortegnet igjen. Strengen er trukket opp ved $x=\pi/4$, der $\sin(4x)$, $\sin(8x)$ og så videre er null. Når vi slipper den, mangler disse svingningene. Hvor vi knipser en gitarstreng, påvirker altså klangen. Sammenlign `N = 3` og `N = 4`. Prøv så 5. Her avtar størrelsen på koeffisientene minst like raskt som en konstant delt på $n^2$. Firkantbølgen har sprang og trenger flere ledd for å få fram de bratte overgangene.
