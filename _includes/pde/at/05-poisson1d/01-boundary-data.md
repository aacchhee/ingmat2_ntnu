### Poissonligningen i én dimensjon

Vi kjenner stigningen til en kurve i form av den deriverte $u_x$. Hvordan endrer stigningen seg? Det forteller den andrederiverte $u_{xx}$ oss. I Poissonligningen

$$
u_{xx}=f(x)
$$

er denne endringen gitt. Vi kan finne $u$ ved å integrere to ganger.

### En lineær løsning uten kildeledd

Hvis $f(x)=0$, får vi

$$
u_x=A,\qquad u(x)=\int u_x\,dx=Ax+B.
$$

Gir vi kurven endepunktene $(0,a)$ og $(1,b)$, må $B=a$ og $A+B=b$. Dermed er $u(x)=a+(b-a)x$ den rette linjen mellom punktene.

### Verdier og deriverte ved endepunktene

I flere dimensjoner skriver vi Poissonligningen som

$$
\Delta u(\vec{x})=f(\vec{x}),\qquad \vec{x}\in\Omega.
$$

Laplace-operatoren $\Delta$ er summen av de andrederiverte i hver koordinatretning. På randen $\partial\Omega$ til området $\Omega$ kan vi gi ulike opplysninger.

- Med **dirichletbetingelser** gir vi verdien $u=g$ på randen, slik vi gjorde i eksempelet med den rette linjen.
- Med **neumannbetingelser** gir vi den deriverte $\partial u/\partial n=\nabla u\cdot\vec{n}=g$ på randen. Her er $\vec{n}$ en enhetsnormal som peker ut av området. På intervallet $[0,1]$ blir den utadrettede deriverte $-u_x(0)$ til venstre og $u_x(1)$ til høyre.

Hvis vi bare kjenner de deriverte, kan vi flytte hele kurven opp eller ned. For eksempel har alle linjene $u(x)=2x+B$ samme stigning. På et sammenhengende, avgrenset område bestemmer rene neumannbetingelser løsningen opp til en konstant, forutsatt at dataene passer sammen. For et tilstrekkelig glatt område og glatte data krever dette

$$
\int_\Omega f\,dV=\int_{\partial\Omega}g\,dS.
$$

Vi summerer bidrag fra hele området på venstre side og fra hele randen på høyre side. I tre dimensjoner er $dV$ et lite volumelement og $dS$ et lite flateelement på randen. I planet bruker vi tilsvarende areal og buelengde.

På intervallet sier dette at $\int_0^1 f(x)\,dx=u_x(1)-u_x(0)$. Vi kan feste konstanten ved å oppgi middelverdien til $u$.

Vi kan også gi verdier på én del av randen og deriverte på en annen. En *robinbetingelse* kombinerer dem i samme ligning, for eksempel $u+\partial u/\partial n=g$.

Du kan gå rett til [Laplace-ligningen på et kvadrat](#kvadrat) eller lese om Green-funksjonen først.

### Fordypning utenfor pensum – analytiske løsninger

På enhetsdisken $D=\{(x,y):x^2+y^2<1\}$ kan vi for eksempel løse

$$
\Delta u=1\ \text{ i }D,\qquad u=0\ \text{ på }\partial D
$$

ved å prøve $u(x,y)=(x^2+y^2-1)/4$. Da er $u_{xx}=u_{yy}=1/2$, og på sirkelen $x^2+y^2=1$ får vi $u=0$.

Hva om vi bytter ut $1$ med et glatt kildeledd $f$? På den samme disken med null randverdier kan vi skrive løsningen ved hjelp av en *Green-funksjon* $G$.

$$
u(\vec{x})=\int_D G(\vec{x},\vec{y})f(\vec{y})\,dA_{\vec{y}},
$$

$$
G(\vec{x},\vec{y})=\frac{1}{2\pi}\log
\frac{\|\vec{x}-\vec{y}\|}
{\sqrt{1-2\vec{x}\cdot\vec{y}+\|\vec{x}\|^2\|\vec{y}\|^2}}.
$$

Her er $dA_{\vec{y}}$ et arealelement ved punktet $\vec{y}$. Når $\|\vec{x}\|=1$, er telleren og nevneren like, så logaritmen blir null. Ved $\vec{x}=\vec{y}$ har logaritmen en singularitet, men integralet er endelig. Det kan likevel være vanskelig å regne ut. Endrer vi formen på området, må vi som regel finne en ny Green-funksjon.

### Laplace-ligningen på et kvadrat {#kvadrat}

Vi går tilbake til randverdier. På et kvadrat kan vi kontrollere en løsning ved direkte innsetting. Vi trenger hyperbolsk sinus, definert ved $\sinh z=(e^z-e^{-z})/2$. Ligningen

$$
u_{xx}(x,y) + u_{yy}(x,y) = 0, \quad 0<x<1,\;\; 0<y<1
$$

med randbetingelsene $u(x,0)=u(0,y)=u(1,y)=0$ og $u(x,1)=\sin(\pi x)$ har løsningen

$$
u(x,y) = \frac{\sin(\pi x)\sinh(\pi y)}{\sinh(\pi)}
$$

Prøv å derivere uttrykket. Du får $u_{xx}=-\pi^2u$ og $u_{yy}=\pi^2u$, så summen er null. Vi bruker denne løsningen til å kontrollere beregningene i [kapittel 7](pde-07-poisson2d.qmd#solution-error).
