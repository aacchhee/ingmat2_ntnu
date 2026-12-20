### Hva sier ligningen?

En **partiell differensialligning**, ofte forkortet PDE, er en ligning med partiellderiverte av en ukjent funksjon. I en ensartet stav uten indre varmekilder kan vi bruke **varmeligningen**

$$
u_t=\kappa u_{xx}.
$$

Fra energibalansen får vi **temperaturledningstallet** $\kappa=K/C$. Det er positivt og beskriver hvor raskt temperaturforskjeller jevnes ut. Vi måler $\kappa$ i cm²/s og skriver `kappa` i Python. Der profilen krummer oppover, er $u_{xx}>0$ og temperaturen stiger. En rett temperaturprofil har $u_{xx}=0$. Da kan det strømme varme gjennom hele staven uten at temperaturen endrer seg noe sted.

### Prøv en annen stav

I et eget eksempel er $\kappa=1$ og vi får forslaget $u(x,t)=20+x^2+2t$. Vi deriverer og finner

$$
u_t=2,\quad u_x=2x,\quad u_{xx}=2.
$$

Begge sider i varmeligningen er 2 for alle $x$ og $t$. Dette er en løsning. Koden regner ut forslaget i noen punkter tett ved $x=1$ og $t=1$. Slik anslår den $u_t$ og $u_{xx}$, som i [1.2](#endring), men med et mye kortere steg `d`. Hva skjer hvis vi erstatter $2t$ med $3t$? Prøv å endre `a`.

```{pyodide-python}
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

Med `a = 3` blir forskjellen 1. Da oppfyller forslaget ikke ligningen. Sett `a = 2` igjen og erstatt `x**2` med `x**3`. Nå er $u_{xx}=6x$, så forskjellen blir $-4$ ved $x=1$. En prøve i ett punkt kan avsløre en feil, men den beviser ikke at en formel gjelder overalt.

### Hvilken stav beskriver løsningen?

Ved start gir forslaget $20+x^2$. Ved venstre ende gir det $20+2t$. Dette stemmer ikke med tabellen i første fane. For å velge riktig løsning trenger vi også **startverdier** langs staven og **randverdier** ved endene. Med disse opplysningene har varmeligningen bare én løsning. Tabellen er et grovt anslag for denne løsningen. I [kapittel 4](pde-04-rod.qmd#oppdater) regner vi ut tabellen fra de samme opplysningene.
