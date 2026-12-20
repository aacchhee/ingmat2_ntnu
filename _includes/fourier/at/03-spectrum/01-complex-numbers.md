### To tall i én pil

Et komplekst tall $z=a+jb$ har realdel $a$ og imaginærdel $b$. Den imaginære enheten $j$ oppfyller $j^2=-1$. Den skrives ofte $i$ i matematikk og `1j` i Python.

Tegn pilen fra origo til $(a,b)$. Lengden er $r=|z|=\sqrt{a^2+b^2}$. Vinkelen $\theta$ måles fra positiv reell akse mot klokken. For $z\ne0$ finner `atan2(b, a)` riktig kvadrant, også når $a=0$. Med **Eulers formel** får vi

$$
z=r(\cos\theta+j\sin\theta)=re^{j\theta}.
$$

For $3-2j$ er lengden $\sqrt{13}$ og vinkelen omtrent $-0{,}588$ radianer. For $-3j$ peker pilen rett ned, så $-3j=3e^{-j\pi/2}$. I null har pilen ingen bestemt retning.

### To piler som går hver sin vei

Når vi bytter $\theta$ med $-\theta$, beholder cosinus fortegnet og sinus skifter. Legg sammen eller trekk fra for å få

$$
\begin{aligned}
\cos\theta&=(e^{j\theta}+e^{-j\theta})/2,\\
\sin\theta&=(e^{j\theta}-e^{-j\theta})/(2j).
\end{aligned}
$$

Prøv $\theta=\pi/3$. Hvilke deler av pilene opphever hverandre når vi legger dem sammen?

```{.pyodide-python}
#| label: fourier-spectrum-complex-arrows
import numpy as np
import matplotlib.pyplot as plt

vinkel = np.pi/3
z = np.exp(1j*vinkel)
fig, ax = plt.subplots(figsize=(4, 4))
for p in [z, z.conjugate()]:
    ax.plot([0, p.real], [0, p.imag], "o-")
ax.plot(z.real, 0, "ks", label="Gjennomsnitt")
ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), aspect="equal",
       xlabel="Realdel", ylabel="Imaginærdel")
ax.grid()
ax.legend()
plt.show()
```

`z.conjugate()` speiler pilen i den reelle aksen. Sett `vinkel = 2*np.pi/3`. Selv om lengdene er de samme, har gjennomsnittet nå skiftet fortegn.
