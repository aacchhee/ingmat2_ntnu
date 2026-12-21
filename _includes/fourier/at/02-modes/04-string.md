### Hva skjer med koeffisientene?

Sett $k_n=2\pi n/L$. Når vi deriverer ett ledd, blir cosinus til minus sinus og sinus til cosinus. Begge får en faktor $k_n$.

$$
\begin{aligned}
s_n(x)&=a_n\cos(k_nx)+b_n\sin(k_nx),\\
s_n'(x)&=k_n b_n\cos(k_nx)\\
&\quad-k_n a_n\sin(k_nx),\\
s_n''(x)&=-k_n^2 s_n(x).
\end{aligned}
$$

Ved integrasjon av et ledd med $n\ge1$ får vi i stedet $(a_n\sin(k_nx)-b_n\cos(k_nx))/k_n$ pluss en konstant. Konstantleddet $a_0/2$ gir $a_0 x/2$.

For en endelig sum kan vi alltid regne ledd for ledd. For en kontinuerlig, periodisk funksjon som er stykkevis to ganger kontinuerlig deriverbar med endelige ensidige derivertverdier, gir den deriverte rekken $f'$ der $f'$ er kontinuerlig. Ved en knekk får vi gjennomsnittet av stigningstallene.

### En knekk gir en firkantbølge

Gjenta $|x|$ fra $-\pi$ til $\pi$. Stigningstallet er $-1$ før null og $1$ etter null. Vi kjenner igjen [firkantbølgen](#square-wave), nå med periode $2\pi$. For odde $n$ har selve kurven cosinuskoeffisient $-4/(\pi n^2)$ og den deriverte sinuskoeffisient $4/(\pi n)$. For positive partall er begge null. Gjennomsnittet av $|x|$ er $\pi/2$.

Prøv derimot å derivere en sagtann med et sprang i skjøten. Mellom sprangene er stigningstallet 1. En sum av deriverte sinus- og cosinusledd har gjennomsnitt null. Spranget gjør at vi ikke kan bruke regelen som om kurven var kontinuerlig.

### Sjekk ligningen først

En **partiell differensialligning** inneholder partiellderiverte av en ukjent funksjon. For $u(x,t)$ er $u_t$ endringen per tidsenhet på et fast sted, mens $u_x$ er stigningstallet langs $x$ ved fast tid.

For $u=e^{x-t}$ får vi $u_t=-e^{x-t}$ og $u_x=e^{x-t}$. Dermed er $u_t+u_x=0$. Det gjelder også $A+B e^{x-t}$ for konstanter $A,B$. Prøv $e^{x+t}$ og $e^{2x+t}$ på samme måte.

I en lineær ligning med null på høyre side kan vi legge sammen løsninger og gange dem med faste tall. Dette er **superposisjon**. Startverdier og verdier på kanten må kombineres med de samme vektene.

### Følg ett sinusledd

Vi ser på en ensartet, stram streng uten demping, med så små utslag at den bare heller litt. Vi velger enheter slik at lengden og bølgefarten begge er 1. Utslaget $u(x,t)$ oppfyller da **bølgeligningen** $u_{tt}=u_{xx}$ for $0<x<1$. Fordi ligningen er lineær, kan vi måle utslaget i en annen enhet, for eksempel millimeter. Endene er festet, så $u(0,t)=u(1,t)=0$. Vi starter med formen $g(x)$ og slipper uten å dytte. Det betyr $u(x,0)=g(x)$ og $u_t(x,0)=0$.

For $g(x)=\sin(n\pi x)$ er løsningen
$$
u_n(x,t)=\sin(n\pi x)\cos(n\pi t).
$$
Enten vi deriverer to ganger i $x$ eller to ganger i $t$, får vi faktoren $-(n\pi)^2$. Ved $t=0$ er cosinus lik 1 og den deriverte av den lik 0. Sjekk selv endene.

Leddet $u_n$ gjentar seg etter tiden $2/n$. For en streng med lengde $a$ og bølgefart $c$ er frekvensen $nc/(2a)$. Det er $n$ ganger grunnfrekvensen $c/(2a)$. Derfor gjentar hele bevegelsen seg etter tiden $2a/c$. Svingningene kan høres som én tone med en bestemt klang.

### Bland to svingninger

La $g(x)=\sin(4\pi x)-3\sin(\pi x)$. Vi leser av $b_4=1$ og $b_1=-3$. Resten er null. Løsningen er $u_4-3u_1$. Prøv først å forutsi hvilke ledd som er igjen ved tiden $t=0{,}5$.

```{.pyodide-python}
#| label: fourier-modes-string-two-modes
import numpy as np
import matplotlib.pyplot as plt

t = 0.5
x = np.linspace(0, 1, 401)
kort = np.sin(4*np.pi*x)
lang = -3*np.sin(np.pi*x)
u = kort*np.cos(4*np.pi*t) + lang*np.cos(np.pi*t)

fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(x, kort+lang, "--", label="Start")
ax.plot(x, u, label=f"t = {t}")
ax.set(xlabel="Sted", ylabel="Utslag", ylim=(-4, 4))
ax.legend()
plt.show()
```

Ved $t=0{,}5$ er bare den korte bølgen synlig. Ved $t=2$ er hele startformen tilbake. At den lange bølgen har null utslag et øyeblikk, betyr altså ikke at bevegelsen har stoppet.
