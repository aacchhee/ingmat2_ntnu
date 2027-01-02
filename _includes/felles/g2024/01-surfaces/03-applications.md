### Fra måletabell til flate {#measured-surface}

#### Hvor ligger den høyeste delen av tomta? {#raw-height}

I skålen fant vi høyden når vi visste hvor langt vi hadde flyttet målespissen mot høyre og fram. Nå skal vi planlegge en gangsti over en tomt. Her får vi et sted ved å gå et visst antall meter øst og nord. Vi har ingen formel for terrenget. Vi har bare disse 20 avlesningene. De er simulerte, og vi skal regne dem om til høyder over havet.

| $y$ / $x$ | 0 | 3 | 6 | 9 | 12 |
|:---|---:|---:|---:|---:|---:|
| **0**  | 12 | 20 | 35 | 30 | 45 |
| **4**  | 10 | 26 | 46 | 36 | 55 |
| **8**  | 5  | 4  | 30 | 44 | 60 |
| **12** | 2  | 11 | 33 | 51 | 72 |

Les avstandene i meter fra det sørvestre hjørnet. $x$ øker mot øst, $y$ mot nord. Mellom to **kolonner** er det 3 m. Mellom to **rader** er det 4 m. Hvilken rad følger sørkanten?

**Kalibrer før dere tegner.** To merker har kjent høyde. Ved 10,00 m leser vi 0. Ved 10,50 m leser vi 50. Vi antar en rett linje mellom råverdi og høyde. Hvor mange centimeter svarer én enhet til?

Stigningstallet er $(10{,}50-10{,}00)/50=0{,}01$ meter per enhet. Råverdien $r$ gir høyden i meter

$$
z=10+\frac{r}{100}.
$$

Et tredje merke på 10,30 m gir 29. Hvor mye bommer vi? Hold dette merket utenfor når dere finner linjen. Da kan dere bruke det til å **kontrollere** kalibreringen.

Gå 6 m øst og 4 m nord. Vi går to kolonner bort og én rad ned i tabellen. Råverdien er 46, så $f(6,4)=10+46/100=10{,}46$ m. Slik får vi en funksjon på et **diskret rutenett**. Hvert målepunkt har én høyde. Mellom punktene står spørsmålet åpent.

I Python teller vi fra null. `z[i, j]` betyr **rad først**, så kolonne. Stedet er (`x[j]`, `y[i]`). Her blir det `z[1, 2]`. Finn også `z[2, 1]` på papir. Hvor havner du hvis du bytter om indeksene?

::: {.reading-step title="Gå i dybden · Hvor havner vi hvis vi bytter rad og kolonne?"}
På en annen tomt starter begge aksene på 0. Det er 2 m mellom kolonnene og 5 m mellom radene. Vi teller fra null.

- `z[1, 2]` ligger $2\cdot2=4$ m øst og $1\cdot5=5$ m nord. I `z[1, :]` ligger alle punktene like langt nord.
- `z[2, 1]` ligger $1\cdot2=2$ m øst og $2\cdot5=10$ m nord. I `z[:, 1]` ligger alle punktene like langt øst.

Hva om vi halverer avstanden mellom radene? Det første punktet får ny nordkoordinat $1\cdot2{,}5=2{,}5$ m. Østkoordinaten er fortsatt 4 m. Kolonet betyr at vi tar med alle indeksene langs den andre aksen.
:::

[Matematikkverksted · Tegn et fargekart av en måletabell](guide-00-python.qmd#measurement-table). Se etter rad og kolonne. Bokstavene kan skifte, men raden kommer alltid først.

Kjør vinduene i denne fanen ovenfra og ned. Bytt `i, j = 1, 2` til `i, j = 2, 1` og sjekk begge stedene.

```{.pyodide-python}
#| label: felles-surfaces-calibrate-grid
import numpy as np

x = np.array([0, 3, 6, 9, 12])  # m øst
y = np.array([0, 4, 8, 12])     # m nord
raa = np.array([[12, 20, 35, 30, 45],
                [10, 26, 46, 36, 55],
                [ 5,  4, 30, 44, 60],
                [ 2, 11, 33, 51, 72]])
z = 10 + raa/100
i, j = 1, 2
print("Rader og kolonner", z.shape)
print("Øst og nord (m)", x[j], y[i])
print("Høyde (m)", z[i, j])
```

Hvorfor kan vi velge kolonne 4, men ikke rad 4? Prøv det nordøstre hjørnet.

**Planlegg en kontroll.** Merk av et nytt sted 3,3 m øst og 4,4 m nord. Der skal vi senere prøve et anslag. Hold avlesningene derfra utenfor kartet.

### To profiler gjennom samme punkt {#grid-profiles}

Tegn et kryss gjennom $(6,4)$ på kartet. Den vannrette streken følger raden med $y=4$. Den loddrette følger kolonnen med $x=6$. I begge tilfeller ser vi et [loddrett snitt av terrenget](#vertical-sections) når vi tegner høyden fra siden.

Langs raden starter profilen på $10{,}10$ m og ender på $10{,}55$ m. Skriv ned de fire høydene langs kolonnen. I Python betyr `:` «ta med alle» på den plassen. Hvor mange prikker får hver kurve?

```{.pyodide-python}
#| label: felles-surfaces-grid-profiles
import matplotlib.pyplot as plt

rad, kolonne = 1, 2
print("Fra vest (m)", z[rad, :])
print("Fra sør (m)", z[:, kolonne])
plt.plot(x, z[rad, :], "o-", label="Fra vest")
plt.plot(y, z[:, kolonne], "s--", label="Fra sør")
plt.xlabel("Avstand fra kanten (m)")
plt.ylabel("Høyde (m)")
plt.legend()
plt.show()
```

Finn høyden $10{,}46$ m på begge kurvene. Hvorfor leser du av to forskjellige avstander? Bytt bare `rad` til `0`. Hvilken kurve ligger i ro?

#### Hvor godt kan vi gjenta målingen? {#repeat-profile}

Vi går samme rad en gang til. Ved $x=0$ får vi 10,11 m mot 10,10 m første gang. Forskjellen er +1 cm. Hvor er forskjellen størst i absoluttverdi?

```{.pyodide-python}
#| label: felles-surfaces-repeat-profile
import numpy as np
import matplotlib.pyplot as plt

forste = z[1, :]
andre = np.array([10.11, 10.24, 10.46, 10.37, 10.54])
print("Forskjell (cm)", np.round(100 * (andre - forste), 1))
plt.plot(x, forste, "o-", label="Første tur")
plt.plot(x, andre, "s--", label="Andre tur")
plt.xlabel("Øst (m)")
plt.ylabel("Høyde (m)")
plt.legend()
plt.show()
```

Vil en endring på 1 cm være lett å oppdage? Gjenta målingen **samme sted** for å undersøke variasjon. Mål på **et nytt sted** for å prøve en forutsigelse.

### Hvor på kartet ligger rad 0? {#terrain-map}

På kartet skal nord være opp. Øverst i tabellen står den sørligste raden. Pek ut hvor råverdien 2 må havne på kartet før du kjører koden.

`pcolormesh` gir hvert målepunkt en farge. `contour` anslår hvor terrenget krysser de valgte høydene. Mellom 10,26 og 10,46 m ligger 10,36 m midt imellom. Hvis bakken er rett her, krysser denne nivåkurven raden ved $x=3+3/2=4{,}5$ m.

```{.pyodide-python}
#| label: felles-surfaces-terrain-map
import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(5, 4))
kart = ax.pcolormesh(x, y, z, shading="nearest", cmap="viridis")
fig.colorbar(kart, label="Høyde (m)")
linjer = ax.contour(x, y, z, levels=[10.2, 10.36, 10.5], colors="white")
ax.clabel(linjer, fmt="%.2f")
X, Y = np.meshgrid(x, y)
ax.scatter(X, Y, color="black", s=12)
ax.set(xlabel="Øst (m)", ylabel="Nord (m)", aspect="equal",
       xticks=x, yticks=y, xlim=(0, 12), ylim=(0, 12))
plt.show()
```

De svarte prikkene viser hvor vi målte. Ett fargefelt viser verdien ved nærmeste prikk. Bytt `10.36` til `10.40`. Hvilken vei flytter linjen seg mellom de to prikkene?

Se nå de samme punktene fra siden. `meshgrid` lager ett koordinatpar for hver høyde. Hvor venter du å se et søkk?

```{.pyodide-python}
#| label: felles-surfaces-terrain-surface
import numpy as np
import matplotlib.pyplot as plt

X, Y = np.meshgrid(x, y)
ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, z, cmap="viridis", alpha=0.65)
ax.scatter(X, Y, z, color="black", depthshade=False)
ax.set(xlabel="Øst (m)", ylabel="Nord (m)", zlabel="Høyde (m)")
plt.show()
```

Høyden er strukket i figuren. Sammenlign tallene på aksene før du vurderer hvor bratt det er. I et bilde vises gjerne rad 0 øverst. Hva må du vite om aksene før du sammenligner bildet med kartet?

### Har vi funnet toppen? {#measured-peak}

Finn største og minste råverdi i tabellen. Regn om begge til meter. `np.argmax` finner plassen til den største verdien når vi leser rad for rad. `np.unravel_index` gjør plassen om til rad og kolonne. Hvilke koordinater skal komme ut?

```{.pyodide-python}
#| label: felles-surfaces-measured-peak
import numpy as np

plass = np.argmax(z)
i, j = np.unravel_index(plass, z.shape)
print("Rad og kolonne", i, j)
print("Øst og nord (m)", x[j], y[i])
print("Høyde (m)", z[i, j])
```

Bytt `argmax` med `argmin`. Kontroller plasseringen mot fargekartet.

Tenk deg nå en liten jordhaug midt mellom fire prikker. Den kan stikke opp over **alle** målingene uten å endre ett tall i tabellen. Selv en glatt tegning bygger på antakelser om det som ligger mellom punktene. Flere tegnede linjer gir oss ingen nye målinger.

Hvor ville du målt på nytt for å undersøke en slik haug? I [ukesoppgaven](#bike-readings) kan et søkk mellom punktene få betydning for hvor mye vann vi må fjerne.

::: {.reading-step title="Gå i dybden · Hvor ville du satt den neste prikken?"}
Se for deg at du står ved den høyeste prikken på kartet. Der målte vi 10,72 m. Litt lenger sør ser du en liten haug mellom fire målepunkter. Kan toppen av haugen ligge høyere enn der du står?

De fire punktene ligger 9 og 12 m øst, 4 og 8 m nord. For å treffe midten går vi halvveis i hver retning. Det gir $(9+12)/2=10{,}5$ m øst og $(4+8)/2=6$ m nord.

Tenk deg at vi måler 10,81 m der. Da har vi funnet et sted som ligger $10{,}81-10{,}72=0{,}09$ m, altså **9 cm høyere**. Alle de 20 gamle målingene stemmer fortsatt. Nå har vi 21 punkter på kartet. Hvor sikker er du på at vi traff akkurat toppen av haugen?
:::

### Hvordan måler vi temperaturen på platen? {#electrical}

På tomta regnet vi om en avlesning til høyde. Hvordan kan vi gjøre noe lignende når måleren gir oss volt og vi vil ha grader? Ved $(-1,2)$ cm på [prøveplaten](#match-maps) har en føler spenning 1,10 V ved strøm 0,01 A. Ohms lov $U=IR$ gir motstanden $R=1{,}10/0{,}01=110$ ohm.

Ved 0 °C er motstanden 100 ohm. Den øker med 0,4 ohm per grad. Vi anslår derfor temperaturen til $(110-100)/0{,}4=25$ °C. Stemmer det med kartet?

```{.math-exercise}
#| label: felles-surfaces-plate-comparison
#| field-labels: Modellens temperatur, Måling minus modell
#| partial-credit: true
Temperaturmodellen for en plate er $T(x,y)=40-(x-1)^2-(y+1)^2$ i °C, med $x$ og $y$ i cm. En føler i $(-1,2)$ måler 25 °C.
Hvilken temperatur gir modellen i dette punktet? _[27] °C.
Regn ut målt temperatur minus modellens temperatur. Ta med fortegnet. _[-2] °C.
```

Hva forteller fortegnet om hvilken temperatur som er høyest? Hvordan ville du undersøkt om avviket er like stort andre steder på platen?

::: {#sensor-voltage .reading-step title="Gå i dybden · Hva bør voltmeteret vise når vi dobler temperaturen?"}
Vi sender strømmen $I$ gjennom en temperaturføler og måler spenningen $U$. Ohms lov gir $U=IR$. Når temperaturen $T$ er målt i grader celsius, er motstanden i ohm gitt ved $R(T)=100+0{,}4T$. Sett dette uttrykket inn i Ohms lov. Da kan vi beregne spenningen for ulike temperaturer og strømmer.

$$
U(I,T)=I(100+0{,}4T).
$$

Temperaturen øker fra 25 til 50 °C. Tror du spenningen blir dobbelt så stor?

```{.pyodide-python}
#| label: felles-surfaces-sensor-voltage
I = 0.01
for T in [0, 25, 50]:
    R = 100 + 0.4*T
    U = I*R
    print(T, "°C", round(U, 2), "V")
```

`round(U, 2)` avrunder til to desimaler. Les av spenningen ved 0 °C. Hvordan kan denne målingen hjelpe deg å forklare forskjellen mellom de to neste?

Bytt bare strømmen til `0.02`. Hva skjer med spenningene? Bruk formelen til å forklare det du ser. I modellen regner vi med at strømmen ikke varmer opp føleren merkbart.
:::

```{.math-exercise}
#| label: felles-surfaces-sensor-reading
#| field-labels: Motstand i ohm, Temperatur i grader
#| partial-credit: true
I en temperaturføler er spenningen $U=2{,}32$ V og strømmen $I=0{,}02$ A. Motstanden $R$ måles i ohm og temperaturen $T$ i °C.
Finn først motstanden $R=U/I$. _[116] ohm.
Bruk så $R=100+0{,}4T$. Hvilken temperatur måler vi? _[40] °C.
```

Hvorfor må vi kjenne strømmen i tillegg til spenningen? Ved samme spenning betyr en større strøm at motstanden er mindre. Da gir modellen en lavere temperatur.

### Når får vi samme verdi? {#same-level}

På en høydekurve kan du gå fra punkt til punkt uten at høyden endrer seg. Tenk deg at vi vil holde noe annet fast, for eksempel prisen på en kjøretur. Hvilke kombinasjoner av kjørelengde og antall stopp kan vi velge?

::: {#chemistry-materials .reading-step title="Gå i dybden · Hvor mye salt trenger vi til en liter til?"}
Med $m$ gram salt i $V$ liter løsning er konsentrasjonen $m/V$ gram per liter. For å holde 4 gram per liter trenger vi $m=4V$. Til 2 liter løsning trenger vi 8 gram salt. Vil vi ha 3 liter med samme konsentrasjon, må vi ha 12 gram til sammen. Vi kan velge alle positive volum. Ved null liter ville vi delt på null.
:::

#### Logistikk · samme budsjett {#logistics}

Et antall stopp må være et heltall. Hva skjer da med nivåkurven?

```{.math-exercise}
#| label: felles-surfaces-delivery-budget
#| field-labels: Kostnad for stopp, Kjørelengde
#| partial-credit: true
En tur på $x$ km med $n$ stopp koster $K(x,n)=10x+50n$ kr. Du har 400 kr og må gjøre 6 stopp.
Hva koster stoppene alene? _[300] kr.
Hvor langt kan du da kjøre for resten av pengene? _[10] km.
```

::: {#thermodynamics .reading-step title="Gå i dybden · Kan vi doble volumet og beholde trykket?"}
For en fast gassmengde gir den ideelle gassloven $p=kT/V$ med konstant $k$. Her er $T$ temperaturen i kelvin og $V$ volumet. Fra 150 K og 2 liter går vi til 300 K og 4 liter. Både $150/2$ og $300/4$ gir 75. Trykket er altså det samme. Hva skjer hvis vi bare dobler volumet?
:::

### Kart og felt {#maps-fields}

På kartet over tomta hører én høyde til hvert målepunkt. Hva kan vi legge inn på et kart over en bekk?

#### Fysikk · fart og retning i en bekk {#physics}

Temperaturen gir ett tall på hvert sted, et **skalarfelt**. Vannets hastighet gir en pil på hvert sted, et **vektorfelt**. En kork driver 3 cm øst og 4 cm nord på ett sekund. Hvor lang er hastighetspila i cm/s?

::: {#computer-science .reading-step title="Gå i dybden · Hva ligger i én piksel?"}
Et bilde deler flaten i piksler. Dette er en *diskretisering*. I rad $i$ og kolonne $j$ får vi én lysstyrke i gråtoner eller tre fargeverdier, for eksempel $(180,60,20)$ for rødt, grønt og blått. I en ren gråtone holder det med ett tall. Hvis det står 180 i en rute og 60 i naboruten på en skala fra 0 for svart til 255 for hvitt, er den første lysest. I et fargebilde må vi også vite hvilken farge hvert tall gjelder.
:::

#### Geomatikk · hvilken sti er brattest? {#geomatics}

Tilbake på tomta vil vi vite hvor tungt det blir å gå opp en bakke. Vi prøver først med et enkelt turkart. Her ser vi to nivåkurver med 5 meter i høydeforskjell. To stier går fra den nedre kurven til den øvre. Målt vannrett er det 100 meter langs den ene stien og 25 meter langs den andre.

For å sammenligne stiene deler vi høydeforskjellen på den vannrette avstanden. Ganger vi resultatet med 100, får vi stigningen i prosent.

```{.math-exercise}
#| label: felles-surfaces-trail-grades
#| field-labels: Lang sti, Kort sti, Forhold mellom stigningene
#| partial-credit: true
To stier stiger begge 5 m. Finn gjennomsnittlig stigning i prosent ved å dele høydeforskjellen på vannrett avstand og gange med 100.
Med 100 m vannrett avstand er stigningen _[5] %.
Med 25 m vannrett avstand er stigningen _[20] %.
Hvor mange ganger så bratt er den korte stien som den lange i gjennomsnitt? _[4]
```

Selv på en slak sti kan det være en bratt kneik. I [neste kapittel](felles-02-partials.qmd#path-slope) bruker vi målingene fra tomta til å sammenligne to stier.
