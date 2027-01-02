### Se til venstre og høyre

Etter ett sekund viser de tre første punktene på staven 60, 30 og 20 °C. Hvor raskt faller temperaturen når vi går mot høyre forbi det midterste punktet? Vi holder tiden fast og måler avstanden i centimeter.

| Sted | 0 cm | 1 cm | 2 cm |
|:---|---:|---:|---:|
| Temperatur (°C) | 60 | 30 | 20 |

Kall temperaturene $V$, $M$ og $H$ fra venstre mot høyre. Avstanden mellom naboer er $h=1$ cm. Ved midtpunktet kan vi anslå $u_x$ på tre måter.

- **Bakover** gir $(M-V)/h$.
- **Forover** gir $(H-M)/h$.
- **Sentral differanse** gir $(H-V)/(2h)$.

Hvilket anslag er uavhengig av $M$? Sjekk ved å endre `M` til 40 etter første kjøring.

### Sammenlign tre stigningstall

```{.pyodide-python}
#| label: pde-grid-three-slopes
V, M, H = 60, 30, 20
h = 1
print("Til venstre:", (M-V)/h)
print("Til høyre:", (H-M)/h)
print("Over begge intervallene:", (H-V)/(2*h))
```

Med $M=30$ får vi $-30$, $-10$ og $-20$ °C/cm. Den sentrale differansen er gjennomsnittet av de to første. I [Taylors formel](felles-04-taylor.qmd#polynomials) har feilene leddene $-hu''(x)/2$ og $+hu''(x)/2$. De faller bort i gjennomsnittet.

For glatte funksjoner gir dette **første ordens nøyaktighet** for de ensidige differansene og **andre ordens nøyaktighet** for den sentrale. Ved små steg blir feilen typisk halvert eller firedelt når vi halverer $h$. Hva om tallene kommer fra en måler?

### Derivasjon av måledata med støy {#noisy-data}

Nå bruker vi det samme regnestykket på bilder av en slede som glir langs en skinne. Vi deler endring i posisjon på tid mellom bildene. Da får vi fart. Under en prøvekjøring kjenner vi bevegelsen. Med tid $t$ i sekunder er posisjonen $s(t)=t^3$ i meter. Ved $t=1$ s er derfor referansehastigheten $s'(1)=3$ m/s. Hvor ofte bør vi lese av posisjonen for å anslå denne hastigheten?

Vi har lagt inn to målefeil. Bruk først de to nærmeste naboene til 1 s ($h=0{,}1$ s), så de to ytterste ($h=0{,}2$ s).

| Tid (s) | Referanse (m) | Målt (m) |
|---:|---:|---:|
| 0,8 | 0,512 | 0,512 |
| 0,9 | 0,729 | 0,723 |
| 1,0 | 1,000 | 1,000 |
| 1,1 | 1,331 | 1,337 |
| 1,2 | 1,728 | 1,728 |

::: {.reading-step title="Gå i dybden · Én millimeter for langt"}
En vogn går med jevn fart 0,5 m/s. Vi anslår farten med en sentral differanse. Bare den siste posisjonen måles 1 mm for langt fram.

- Med $h=0{,}2$ s går vogna $0{,}5\cdot0{,}4=0{,}2$ m mellom ytterpunktene. Vi får $0{,}201/0{,}4=0{,}5025$ m/s.
- Med $h=0{,}1$ s får vi $0{,}101/0{,}2=0{,}505$ m/s. Samme millimeter gir dobbelt så stor fartsfeil.
- Flytt feilen til første posisjon. Da trekker vi fra en millimeter for mye. Med det korte steget får vi $0{,}099/0{,}2=0{,}495$ m/s.
:::

Har du målt samme sted flere ganger? Se [Matematikkverksted · Spredning i gjentatte målinger](guide-00-python.qmd#measurement-repeats).

#### Hva skjer med seks millimeter?

Kall de tre posisjonene ved $1-h$, $1$ og $1+h$ for $V$, $M$ og $H$. Med [sentral differanse](#first-derivative) får vi $(H-V)/(2h)$. Er målefeilene i de to ytterpunktene $e_V$ og $e_H$, blir bidraget til hastighetsfeilen

$$
\frac{e_H-e_V}{2h}.
$$

Ved $h=0{,}1$ s ligger venstre måling 6 mm for lavt og høyre 6 mm for høyt. Det gir $0{,}012$ m delt på $0{,}2$ s, altså **0,06 m/s for mye**. Hva ville skjedd om begge lå 6 mm for høyt?

For $s(t)=t^3$ gir den sentrale differansen uten støy $3+h^2$ ved $t=1$. Halverer vi $h$, blir denne **diskretiseringsfeilen** en firedel så stor. Samtidig dobles bidraget fra en gitt forskjell i målefeil. Hvilket tidssteg tror du gir best sentralt anslag i hver kolonne?

```{.pyodide-python}
#| label: pde-grid-noisy-velocity
#| task: "Anslå hastigheten ved 1 s fra s=t³ og fra målingene. Sammenlign tre differanser ved to tidssteg med 3 m/s. Undersøk hvordan fortegnet på én målefeil påvirker resultatet."
#| feedback-policy: measurement-study
import numpy as np

t = np.array([0.8, 0.9, 1, 1.1, 1.2])
maalt = np.array([0.512, 0.723, 1, 1.337, 1.728])
print("Referanse ved 1 s: 3 m/s")
print("             Fram   Bak   Sentral (m/s)")
for k in [1, 2]:
    h = k*0.1
    print("Tidssteg", h, "s")
    for navn, s in [("Uten støy", t**3), ("Målt     ", maalt)]:
        V, M, H = s[2-k], s[2], s[2+k]
        fram = (H-M)/h
        bak = (M-V)/h
        sentral = (H-V)/(2*h)
        print(navn, f"{fram:7.2f} {bak:6.2f} {sentral:7.2f}")
```

**Prøv selv.** Velg to ulike tidssteg. Regn ut den sentrale differansen fra målingene for hånd og sammenlign feilene. Endre `1.337` til `1.325`. Hvilket anslag ved $h=0{,}1$ s er uendret, og hvorfor?

Hvilket tidssteg ville du valgt for disse målingene? Begrunn svaret med feil i m/s. I [kapittel 4](pde-04-rod.qmd#signal-filter) skal vi beholde alle målepunktene og prøve å dempe støyen før vi deriverer.

::: {.reading-step title="Gå i dybden · Feilen uten målestøy"}

#### Hvilket anslag er best?

La nå $V=u(x-h)$, $M=u(x)$ og $H=u(x+h)$. Når $u$ er glatt, gir [Taylors formel](felles-04-taylor.qmd#polynomials) om $x$ for forover- og bakoverdifferansen

$$
\begin{aligned}
\frac{H-M}{h}&=u'(x)+\frac{h}{2}u''(x)+\frac{h^2}{6}u'''(x)+\dots,\\
\frac{M-V}{h}&=u'(x)-\frac{h}{2}u''(x)+\frac{h^2}{6}u'''(x)+\dots
\end{aligned}
$$

Prikkene står for ledd med høyere potenser av $h$. Den sentrale differansen er gjennomsnittet av de to. Da faller leddene med $h$ bort, og vi får

$$
\frac{H-V}{2h}=u'(x)+\frac{h^2}{6}u'''(x)+\dots
$$

Vi prøver med $u(x)=x^3$. Da er den nøyaktige verdien $u'(1)=3$.

```{.pyodide-python}
#| label: pde-grid-slope-accuracy
def tredjegrad(x):
    return x**3

x = 1
for h in [1, 0.5, 0.25]:
    V = tredjegrad(x-h)
    M = tredjegrad(x)
    H = tredjegrad(x+h)
    forover = (H-M)/h
    sentral = (H-V)/(2*h)
    print("Avstand", h, "Feil forover", abs(forover-3), "Feil sentral", abs(sentral-3))
```

Hvilken feil blir nøyaktig firedelt når du halverer $h$? Prøv enda en halvering.

:::
