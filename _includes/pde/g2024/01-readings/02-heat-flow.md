### Endring per sekund eller per centimeter?

I [tabellen over staven](#space-time) kan vi trekke to temperaturer fra hverandre på to måter. Hvilken enhet får vi når vi leser nedover, og hvilken får vi når vi leser bortover?

Ved $x=1$ cm steg temperaturen fra 30 til 35 grader i løpet av det siste sekundet. Gjennomsnittlig endring var $5$ °C/s. Ser vi i stedet fra 1 til 2 cm ved $t=2$ s, falt temperaturen fra 35 til 22,5 grader. Gjennomsnittlig endring var $-12{,}5$ °C/cm.

Vi skriver $u(x,t)$ for temperaturen på stedet $x$ ved tiden $t$. Når vi lar avstanden eller tidsrommet gå mot null, får vi de [partiellderiverte](felles-02-partials.qmd#coordinate-directions).

- $u_t$ er endring per tidsenhet når vi holder stedet fast.
- $u_x$ er endring per lengdeenhet når vi holder tiden fast.
- $u_{xx}$ forteller hvor raskt stigningen $u_x$ endrer seg langs staven.

### Fra varmestrøm til temperatur

Tenk deg et lite stykke av staven mellom $x$ og $x+h$. Varme strømmer fra varmt til kaldt. Vi regner strøm mot høyre som positiv og lar $J$ være varmestrømmen i watt gjennom et tverrsnitt. I en ensartet stav med konstant tverrsnitt sier Fouriers lov at

$$
J=-K u_x,\qquad K>0.
$$

Her omfatter $K$ både materialets varmeledningsevne og tverrsnittets areal. Faller temperaturen mot høyre, er $u_x<0$ og $J>0$. Men blir stykket varmere av den grunn?

Det avhenger av hvor mye varme som **blir igjen**. Vi antar at det ikke lekker varme gjennom siden, og at det ikke er noen varmekilde inne i staven. Inn kommer $J(x,t)$, ut går $J(x+h,t)$. La $C$ være varmekapasiteten per centimeter. Vi ser på ett tidspunkt og utelater $t$ i skrivemåten for $J$. For et kort stykke er energibalansen omtrent

$$
Ch\,u_t \approx J(x)-J(x+h).
$$

Del på $h$ og la $h$ gå mot null. Da får vi $C u_t=-J_x=K u_{xx}$. Det er altså endringen i varmestrøm langs staven som bestemmer om et punkt blir varmere eller kaldere.

### Sammenlign to øyeblikk

Koden tegner to rader fra tabellen. Pek på stedet der endringen fra første til andre kurve er størst.

```{.pyodide-python}
#| label: pde-readings-two-profiles
import matplotlib.pyplot as plt

x = [0, 1, 2, 3, 4]
fig, ax = plt.subplots()
ax.plot(x, [60, 20, 20, 20, 20], "o--", label="Start")
ax.plot(x, [60, 35, 22.5, 20, 20], "o-", label="Etter 2 s")
ax.set(xlabel="Sted (cm)", ylabel="Temperatur (°C)")
ax.legend()
plt.show()
```

Den største endringen blant målepunktene er 15 grader ved 1 cm. Den varmeste enden har derimot samme temperatur hele tiden. Et høyt tall og en rask endring er to forskjellige opplysninger.

::: {.reading-step title="Gå i dybden · To enheter fra samme måling"}
Tre punkter ligger 2 cm fra hverandre. Ved start er temperaturene 42, 36 og 34 °C fra venstre til høyre. Fire sekunder senere er midten 37 °C.

- Langs staven ved start får vi $(34-42)/4=-2$ °C/cm i gjennomsnitt.
- I midten over tid får vi $(37-36)/4=0{,}25$ °C/s. Temperaturen kan øke selv om den faller mot høyre.
- Først faller temperaturen 6 grader på 2 cm, så 2 grader på 2 cm. Stigningen endres fra $-3$ til $-1$ °C/cm. Anslaget for $u_{xx}$ er $(-1-(-3))/2=1$ °C/cm². Fortegnet passer med oppvarming.

Endre bare startverdien til høyre til 28 °C. Nå blir siste stigning $-4$ °C/cm, og anslaget $(-4+3)/2=-0{,}5$ °C/cm². Da venter vi avkjøling i starten.
:::
