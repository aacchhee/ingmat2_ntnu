### Kan vi se forskjell på to måter å starte på?

Modellstrengen fra fane 6.1 er 10 m lang, begge endene står fast og $c=1$ m/s. I begge forsøk starter vi med $u(x,0)=2\sin(\pi x/10)$ cm. I forsøk A slipper vi strengen fra ro. I forsøk B gir vi strengen starthastigheten $w(x)=\sin(\pi x/10)$ cm/s.

1. Finn perioden i forsøk A. Forutsi utslaget i midten etter 5 og 10 sekunder. Hvorfor holder det ikke å kjenne startformen i forsøk B?
2. Her er $\nu=1/2$, så bølgen går et halvt mellomrom per tidssteg. Skriv opp formelen for første steg og for senere steg. Fyll inn de to manglende bidragene fra krumningen.
3. `w_midt` er starthastigheten i midten i cm/s. Kjør først med `w_midt = 0` og deretter med `w_midt = 1`. Tegn utslaget i midten som funksjon av tiden. Sammenlign med forutsigelsen i A. I hvilket forsøk passerer midten hvilestillingen først?
4. Sett $k=\pi/10$. Prøv en løsning $u(x,t)=A(t)\sin(kx)$ der

   $$
   A(t)=2\cos(ckt)+B\sin(ckt).
   $$

   Bestem $B$ fra starthastigheten i B. Sammenlign den nøyaktige midtverdien med beregningen ved 5 s. Halver både $h$ og $\Delta t$ og gjenta.

```{.pyodide-python}
#| label: pde-string-rest-or-velocity
#| task: "En 10 m lang streng med faste ender og c=1 m/s starter med 2 sin(pi x/10) cm. Sammenlign slipp fra ro og starthastighet sin(pi x/10) cm/s. Bruk ν=1/2. Fullfør første og senere tidssteg, sammenlign med en stående bølge og undersøk feilen ved 5 s."
#| feedback-policy: pde-investigation
import numpy as np
import matplotlib.pyplot as plt

n = 20
h = 10/n
dt = h/2
c = 1
nu = c*dt/h
w_midt = 0
x = np.linspace(0, 10, n+1)
start = 2*np.sin(np.pi*x/10)
start[0] = start[-1] = 0
w = w_midt*np.sin(np.pi*x/10)

u = start.copy()
for i in range(1, n):
    D = start[i-1] - 2*start[i] + start[i+1]
    u[i] = start[i] + dt*w[i]  # Legg til et ledd med D

forrige = start
midt = [start[n//2], u[n//2]]
steg = round(20/dt)
for j in range(1, steg):
    ny = u.copy()
    for i in range(1, n):
        D = u[i-1] - 2*u[i] + u[i+1]
        ny[i] = 2*u[i] - forrige[i]  # Legg til et ledd med D
    forrige = u
    u = ny
    midt.append(u[n//2])

tid = np.linspace(0, 20, steg+1)
print("Ved 5 s:", midt[round(5/dt)])
fig, ax = plt.subplots()
ax.plot(tid, midt)
ax.set(xlabel="Tid (s)", ylabel="Utslag i midten (cm)")
plt.show()
```

`n//2` er nummeret til det midterste punktet når `n` er et partall. Listen `midt` inneholder allerede startverdien og det første steget før tidsløkken begynner. Derfor starter løkken på 1.
