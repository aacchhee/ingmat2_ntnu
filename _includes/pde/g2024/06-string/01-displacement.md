### Hvilken vei beveger punktet seg?

Sett en liten tusjprikk midt på strengen før du løfter den. Når du slipper, går toppene til hver sin side. Hva gjør prikken? Følg den med blikket. Det er bevegelsen opp og ned vi skal beskrive først.

La $u(x,t)$ være utslaget i centimeter fra hvilestillingen. Positive tall betyr at strengen ligger over hvilestillingen. Vi måler posisjonen $x$ langs strengen i meter og tiden $t$ i sekunder.

Når et punkt ligger høyere enn begge naboene, trekker de to delene av strengen det nedover. For små utslag på en ensartet streng uten demping bruker vi **bølgeligningen**

$$
u_{tt}=c^2u_{xx}.
$$

Bølgefarten $c>0$ måles i m/s **langs** strengen. Hastigheten $u_t$ **på tvers** av strengen måles i cm/s. Den er positiv oppover og negativ nedover. Farten til punktet er $|u_t|$. Den andrederiverte $u_{tt}$ er akselerasjonen i cm/s². Punktet kan ha fart selv når akselerasjonen er null. Det er derfor det kan fortsette forbi hvilestillingen.

Vi trenger tre opplysninger i tillegg til ligningen.

- Hvordan ser strengen ut ved start? Vi oppgir $u(x,0)$.
- Hvor raskt og i hvilken retning beveger hvert punkt seg ved start? Vi oppgir $u_t(x,0)$. Når vi slipper uten å dytte, er denne null.
- Hva skjer ved endene? For en streng med lengde $L$ og faste ender er $u(0,t)=u(L,t)=0$.

### Fra krefter til bølgefart

Tenk på en kort bit av strengen med lengde $h$, masse per lengdeenhet $\mu$ og tilnærmet konstant strekkraft $S$. Vi ser bort fra tyngden. For små helninger er delen av kraften på tvers av strengen omtrent strekkraften ganger helningen. Endene av biten trekkes i motsatt retning. Sett $a=u_x(x,t)$ og $b=u_x(x+h,t)$ for helningene i endene av biten. Med alle lengder i meter gir Newtons andre lov

$$
\mu h\,u_{tt}\approx S(b-a).
$$

Del på $h$ og la $h$ gå mot null. Vi får $\mu u_{tt}=S u_{xx}$, altså $c=\sqrt{S/\mu}$. Dobler vi strekkraften, hvor mye øker bølgefarten? Om vi oppgir alle utslag i centimeter i stedet, blir begge sider av bølgeligningen ganget med samme faktor.

### Se på første bevegelse

Vi bruker en 10 m lang modellstreng med $c=1$ m/s, slik at vi kan følge bevegelsen med øynene. Med så liten bølgefart ville en streng spent opp i luften ha hengt langt ned på midten. Tenk derfor på et langt tau som ligger på et glatt gulv og beveger seg sidelengs. Gulvet bærer tyngden, og positive utslag går nå til den ene siden. Vi trekker strengen ut til en liten trekant rundt midten. Avstanden mellom målepunktene er $h=1$ m. Med $\Delta t=1$ s beveger bølgen seg ett mellomrom per steg.

Med null starthastighet blir første anslag for et indre punkt gjennomsnittet av de to naboene ved start. Vi begrunner dette i neste fane. Listen `start` har fem punkter rundt midten. Koden regner ut nye utslag i de tre indre punktene.

```{.pyodide-python}
#| label: pde-string-first-step
start = [0, 0, 2, 0, 0]
for i in [1, 2, 3]:
    ny = (start[i-1] + start[i+1])/2
    print("Plass i listen:", i, "Nytt utslag i cm:", ny)
```

Midten går fra 2 til 0. Punktet på hver side går fra 0 til 1. I stedet for én topp på vei i én retning får vi nå to mindre topper som går hver sin vei.
