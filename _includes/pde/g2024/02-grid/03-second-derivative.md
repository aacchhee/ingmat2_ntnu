### To forskjeller etter hverandre

Vi går tilbake til temperaturene 60, 30 og 20 °C med 1 cm mellom punktene. Fra venstre mot høyre endres stigningen fra $-30$ til $-10$. Det er en økning på 20. Midtpunktene i de to intervallene ligger $h$ fra hverandre. Vi deler derfor forskjellen mellom stigningstallene på $h$.

$$
\begin{aligned}
u_{xx}&\approx\frac{1}{h}\left(\frac{H-M}{h}-\frac{M-V}{h}\right)\\
&=\frac{V-2M+H}{h^2}.
\end{aligned}
$$

Denne tilnærmingen kalles en **andre differanse delt på $h^2$**. Telleren er positiv når midtverdien ligger under gjennomsnittet av naboene. I en stav vil dette bidra til oppvarming.

### Hvorfor hjelper det å bruke begge sider?

I [Taylors formel](felles-04-taylor.qmd#error-bounds) for $H=u(x+h)$ og $V=u(x-h)$ har leddene med odde potenser av $h$ motsatt fortegn. Når vi legger sammen og trekker fra $2M$, får vi for en glatt funksjon

$$
\begin{aligned}
V-2M+H={}&h^2u''(x)\\
&+\frac{h^4}{12}u^{(4)}(x)+\dots
\end{aligned}
$$

Etter divisjon med $h^2$ er første feilledd $h^2u^{(4)}(x)/12$. Når dette leddet dominerer, blir feilen omtrent en firedel når vi halverer $h$. Det er **andre ordens nøyaktighet**.

### Prøv en kurve vi kjenner

La $u(x)=x^4$. Vi vet at $u''(x)=12x^2$, så den nøyaktige verdien ved $x=1$ er 12. Hvilket av de tre anslagene kommer nærmest?

```{.pyodide-python}
#| label: pde-grid-curvature-check
def fjerdegrad(x):
    return x**4

x = 1
for h in [1, 0.5, 0.25]:
    V = fjerdegrad(x-h)
    M = fjerdegrad(x)
    H = fjerdegrad(x+h)
    anslag = (V-2*M+H)/h**2
    print("Avstand", h, "Anslag", anslag, "Feil", abs(anslag-12))
```

Når $h$ halveres, går feilen fra 2 til 0,5 og så til 0,125. Her er $u^{(4)}=24$ og alle høyere deriverte null. Derfor er feilen nøyaktig $2h^2$. Anslagene nærmer seg det riktige svaret når $h$ går mot null. Det er dette vi mener med **konvergens**. Med virkelige målinger må vi også huske at små målefeil kan få stor betydning når vi deler på et lite tall.
