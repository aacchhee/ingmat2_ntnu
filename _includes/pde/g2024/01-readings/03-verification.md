### Hva sier ligningen?

En **partiell differensialligning**, ofte forkortet PDE, er en ligning med partiellderiverte av en ukjent funksjon. I en ensartet stav uten indre varmekilder kan vi bruke **varmeligningen**

$$
u_t=\kappa u_{xx}.
$$

Her er $u_t$ temperaturendringen per sekund på ett sted. På høyre side forteller $u_{xx}$ hvordan temperaturkurven bøyer seg langs staven.

Fra [energibalansen](#heat-flow) får vi **temperaturledningstallet** $\kappa=K/C$. Det er positivt og beskriver hvor raskt temperaturforskjeller jevnes ut. Vi måler $\kappa$ i cm²/s og skriver `kappa` i Python. I [den første tabellen](#space-time) brukte vi $\kappa=0{,}25$ cm²/s.

Der profilen krummer oppover, er $u_{xx}>0$ og temperaturen stiger. En rett temperaturprofil har $u_{xx}=0$. Da kan det strømme varme gjennom hele staven uten at temperaturen endrer seg noe sted.

### Prøv en annen stav

I et eget eksempel er $\kappa=1$ og vi får forslaget $u(x,t)=20+x^2+2t$. Vi deriverer og finner

$$
u_t=2,\quad u_x=2x,\quad u_{xx}=2.
$$

Begge sider i varmeligningen er 2 for alle $x$ og $t$. Dette er en løsning. Koden regner ut forslaget i noen punkter tett ved $x=1$ og $t=1$. Slik anslår den $u_t$ og $u_{xx}$, som i [1.2](#heat-flow), men med et mye kortere steg `d`. Hva skjer hvis vi erstatter $2t$ med $3t$? Prøv å endre `a`.

```{.pyodide-python}
#| label: pde-readings-solution-check
a = 2
kappa = 1

def u(x, t):
    return 20 + x**2 + a*t

# Sjekk ligningen i punktet x = 1, t = 1 med et kort steg d
x = 1
t = 1
d = 0.001
ut = (u(x, t+d) - u(x, t))/d
ux_venstre = (u(x, t) - u(x-d, t))/d
ux_hoyre = (u(x+d, t) - u(x, t))/d
uxx = (ux_hoyre - ux_venstre)/d
print("u_t er omtrent", round(ut, 3), "og u_xx er omtrent", round(uxx, 3))
print("Venstre side minus høyre side:", round(ut - kappa*uxx, 3))
```

Hva forteller en forskjell på 1? Én prøve kan avsløre en feil. For å vise at formelen gjelder overalt, trenger vi regningen med de deriverte.

### Hvilken stav beskriver løsningen?

Med $a=2$ er starttemperaturen $20+x^2$ og temperaturen ved venstre ende $20+2t$. Sammenlign med [tabellen](#space-time). Selv om ligningen stemmer, trenger vi **startverdier** langs staven og **randverdier** ved endene for å velge riktig løsning.
