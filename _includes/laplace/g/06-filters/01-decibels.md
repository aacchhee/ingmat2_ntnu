### Fra et forholdstall til en skala

Her sammenligner vi amplituder av samme slag i samme enhet, for eksempel to spenninger. Da er forholdet mellom dem uten enhet. Ved vinkelfrekvens $\omega$ er forholdet mellom utgangs- og inngangsamplituden $K=|H(j\omega)|$. Vinkelfrekvensen i rad/s er $2\pi$ ganger frekvensen i hertz. I [forrige kapittel](laplace-05-response.qmd#gain-phase) fikk vi for $H(s)=1/(s^2+3s+2)$ og $\omega=2$ at

$$
K=\frac1{2\sqrt{10}}\approx 0{,}158,\qquad
\varphi\approx -108{,}4^\circ.
$$

En inngang med amplitude 20 gir dermed en utgang med amplitude $\sqrt{10}$ når transienten har dødd ut. Vil vi bruke fasen i Python, må vi regne om gradtallet til radianer ved å gange med $\pi/180$.

Det er ofte enklere å tegne både små og store amplitudeforhold på en **desibelskala**. For $K>0$ bruker vi titallslogaritmen,

$$
K_{\mathrm{dB}}=20\log_{10}K,\qquad
K=10^{K_{\mathrm{dB}}/20}.
$$

Desibel er egentlig definert for effektforhold, $10\log_{10}(P_{\mathrm{ut}}/P_{\mathrm{inn}})$. Effekten i en motstand er proporsjonal med amplituden i andre. Over like store motstander blir effektforholdet derfor $K^2$, og $10\log_{10}K^2=20\log_{10}K$.

Forsterkningen i eksempelet blir omtrent $-16$ dB. Ved $0$ dB er amplitudene like. Ved $-20$ dB er utgangsamplituden en tidel av inngangsamplituden. Når $K$ nærmer seg null, går desibeltallet mot minus uendelig.

### Hvorfor bruke logaritmer?

Kobler vi to trinn med amplitudeforhold $K_1$ og $K_2$ etter hverandre uten at de påvirker hverandre, blir det samlede forholdet $K_1 K_2$. I desibel kan vi ganske enkelt legge sammen de to tallene. Vi bruker også at $\log_{10}(a/b)=\log_{10}a-\log_{10}b$ og $\log_{10}(a^n)=n\log_{10}a$ for positive $a,b$.
