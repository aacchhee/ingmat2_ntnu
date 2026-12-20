### Bevaring av en mengde

Vi har kalt en ligning på formen

$$
\frac{\partial u}{\partial t} + \frac{\partial J}{\partial x} = 0
$$

for en **bevaringslov** med **fluks** $J$. Hva er det som bevares?

Tenk deg at vi følger et stoff som strømmer gjennom et rør. La $u(x,t)$ være mengden stoff per lengdeenhet. Fluksen $J(x,t)$ forteller hvor mye stoff som passerer punktet $x$ per tidsenhet. Vi regner strøm mot høyre som positiv.

Hvis stoffet beveger seg med hastighet $v$, er transportfluksen $J=uv$. Ofte kan vi skrive fluksen som en funksjon av $u$ alene, altså $J=f(u)$. For konstant hastighet $a$ får vi $f(u)=au$, slik vi så i [transportligningen](pde-03-transport.qmd#initial-data).

### Strøm gjennom en grense

Hvor mye stoff er det i røret mellom $x=a$ og $x=b$? Vi finner mengden ved å integrere tettheten,

$$
M(t)=\int_a^b u(x,t)\,dx.
$$

For en glatt løsning kan vi bruke bevaringsloven til å regne ut hvor raskt mengden endrer seg.

$$
\frac{dM}{dt}=\int_a^b u_t(x,t)\,dx
=-\int_a^b J_x(x,t)\,dx
=J(a,t)-J(b,t).
$$

Når stoffet strømmer mot høyre, kommer det inn ved $a$ og går ut ved $b$. Hvis det kommer inn 3 gram per sekund og går ut 1 gram per sekund i 2 sekunder, øker mengden med $(3-1)\cdot 2=4$ gram. Er de to fluksene like, holder mengden seg konstant.

Vi kan også regne den totale endringen fra $t_1$ til $t_2$,

$$
M(t_2)-M(t_1)=\int_{t_1}^{t_2}\big(J(a,t)-J(b,t)\big)\,dt.
$$

Denne balansen gir mening selv når det er et sprang i løsningen. Vi kan derfor bruke den til å undersøke bevaring også der vi ikke kan derivere $u$.

**Første gjennomgang.** Husk at fluksen inn minus fluksen ut gir endringen i mengde per tidsenhet. Gå direkte til [4.2 Burgers ligning](#burgers) og følg fluksen $f(u)=u^2/2$ i de tre forsøkene. Du kan komme tilbake til modellene nedenfor etterpå.

### Ficks lover og diffusjon

Ficks lover beskriver hvordan **diffusjon** av et stoff fungerer.

Ifølge Ficks første lov avhenger diffusjonsfluksen av hvordan konsentrasjonen endrer seg med posisjonen,

$$
J(x,t) = -D \frac{\partial u}{\partial x},
$$

hvor $D>0$ er **diffusjonskoeffisienten**. Minustegnet viser at stoffet diffunderer fra høy til lav konsentrasjon. Vi trenger altså å kjenne gradienten $u_x$ for å finne fluksen.

Den andre loven er det vi får når vi setter den første loven inn i bevaringsloven over, altså

$$
\frac{\partial u}{\partial t} - \frac{\partial}{\partial x} \left( D\frac{\partial u}{\partial x}\right)= 0
$$

Legg merke til at vi får **varmeligningen** hvis $D$ er konstant! Varmeligningen beskriver altså diffusjon av varme.

### Transport og diffusjon

Når stoffet både transporteres med hastighet $v(u)$ og diffunderer, er den samlede fluksen $J=uv(u)-D u_x$. Da får vi ligningen

$$
\frac{\partial u}{\partial t} + \frac{\partial}{\partial x}\big( u v(u) \big) - \frac{\partial}{\partial x} \left( D\frac{\partial u}{\partial x}\right)= 0
$$

Dette er en **konveksjons- og diffusjonsligning**. Hva dominerer på en strekning av lengde $L$? Når $v$ og $D$ er konstante, kan vi se på det dimensjonsløse **Péclet-tallet** $\mathrm{Pe}=|v|L/D$. Er tallet mye større enn 1, dominerer transporten på denne lengdeskalaen. Er det mye mindre enn 1, dominerer diffusjonen.

Hvis en kjemisk reaksjon også endrer konsentrasjonen, kan vi legge til et reaksjonsledd $R(u)$ på høyresiden. Da får vi en ligning for **reaksjon, konveksjon og diffusjon**.

### Divergens i flere dimensjoner

La oss ta en kort titt på funksjoner $u(x,y,t)$.

Fluksen blir nå et vektorfelt $\vec{f}=(I,J)$. Komponenten $I$ måler strømmen i $x$-retningen gjennom et loddrett linjestykke, per lengdeenhet og tidsenhet. Tilsvarende måler $J$ strømmen i $y$-retningen gjennom et vannrett linjestykke.

**Oppgave**. Se på strømmen inn og ut av et lite rektangel. Prøv å forklare hvorfor bevaringsloven blir

$$
\frac{\partial u}{\partial t} + \frac{\partial I}{\partial x} + \frac{\partial J}{\partial y} = 0
$$

Vi definerer **divergensen** av et vektorfelt $\vec{f}=(f_1,\ldots,f_n)$ ved

$$
\nabla \cdot \vec{f} = \frac{\partial f_1}{\partial x_1} + \cdots + \frac{\partial f_n}{\partial x_n}.
$$

En bevaringslov i $n$ dimensjoner tar formen

$$
\frac{\partial u}{\partial t} + \nabla \cdot \vec{f} = 0.
$$
