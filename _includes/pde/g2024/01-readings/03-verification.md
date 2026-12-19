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

Begge sider i varmeligningen er 2 for alle $x$ og $t$. Dette er en løsning. Hva skjer hvis vi erstatter $2t$ med $3t$? Prøv å endre `a`.

```{pyodide-python}
#| label: rod-g-rest
# Forslaget er u(x,t) = 20 + x**2 + a*t
a = 2
kappa = 1
ut = a
uxx = 2
print("Venstre side minus høyre side:", ut - kappa*uxx)
```

Med `a = 3` blir forskjellen 1. Da oppfyller forslaget ikke ligningen. I dette eksempelet er begge sider konstante. I andre eksempler kan en prøve i ett punkt avsløre en feil, men den beviser ikke at en formel gjelder overalt.

### Hvilken stav beskriver løsningen?

Ved start gir forslaget $20+x^2$. Ved venstre ende gir det $20+2t$. Dette stemmer ikke med tabellen i første fane. For å velge riktig løsning trenger vi også **startverdier** langs staven og **randverdier** ved endene. I [kapittel 4](pde-04-rod.qmd#oppdater) gjenskaper vi tabellen med disse opplysningene.
