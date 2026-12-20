### Et punkt midt i platen

Vi legger et kvadratisk rutenett på platen. Hvert indre punkt har en nabo til venstre, til høyre, over og under. I dette kapitlet antar vi, som for [staven](pde-01-readings.qmd#heat-flow), at det ikke lekker varme ut gjennom de to store flatene av platen. Varmen strømmer bare langs platen. For en ensartet plate i likevekt uten varmekilder bruker vi **Laplaces ligning**

$$
u_{xx}+u_{yy}=0.
$$

Her er $u(x,y)$ temperaturen og $x,y$ er avstander langs to retninger i platen. Vi bruker [andre differanser](pde-02-grid.qmd#second-derivative) i begge retninger med samme avstand $h$. Kall temperaturen i midten $M$ og de andre temperaturene $V,H,O,U$.

$$
\begin{aligned}
0={}&\frac{V-2M+H}{h^2}\\
    &+\frac{U-2M+O}{h^2}.
\end{aligned}
$$

Ganger vi med $h^2$ og samler de to leddene med $M$, får vi $4M=V+H+O+U$. **I rutenettet er midtverdien gjennomsnittet av de fire naboene.** Dette er en tilnærming til løsningen i den virkelige platen.

Regelen binder punktene sammen. Uten en kilde kan et indre punkt ikke være varmere enn alle sine naboer. Hvis et indre punkt har den største temperaturen på hele gitteret, må alle fire naboene ha samme temperatur. Gjentar vi argumentet, når vi kanten. Dermed må hele løsningen ligge mellom laveste og høyeste temperatur på kanten. Dette kalles et **maksimumsprinsipp** og gir oss en nyttig kontroll.

### Endre den varme kanten

```{.pyodide-python}
#| label: pde-plate-neighbour-average
venstre_kant = 20
hoyre = 20
over = 80
under = 20
midt = (venstre_kant + hoyre + over + under)/4
print("Temperatur i midten:", midt)
```

Vi får 35 grader. Hvis temperaturen over punktet økes med 4 grader og resten er uendret, stiger midtverdien med én grad. Hva ville skjedd hvis alle fire temperaturene økte med 4 grader?
