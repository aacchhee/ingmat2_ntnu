### Hva skal stå i feltet?

Regn på papir først. Står det $x=$ foran feltet og cm etter, skriver du bare tallet. Har du fått $2{,}5$ cm, skriver du `2.5`. Står det ett felt for $x$ og ett for $y$, skriver du én koordinat i hvert felt.

I et matematikkfelt skriver du et tall eller et uttrykk med tastaturet. Velg **Inntastingshjelp** ved oppgaven for å se skrivemåtene, og **Sjekk** når du er klar. Står du fast, kan du [be om et hint](#ai-help).

### Fra papir til tastatur

| På papiret | I svarfeltet |
|:--|:--|
| $-2{,}5$ | `-2.5` |
| $\dfrac{3}{7}$ | `3/7` |
| $3x$ | `3*x` eller `3x` |
| $x^2$ | `x^2` eller `x**2` |
| $\dfrac{x+1}{2x}$ | `(x+1)/(2*x)` |
| $\sqrt{1+x^2}$ | `sqrt(1+x^2)` |
| $\pi$ og $\sin(\pi/4)$ | `pi` og `sin(pi/4)` |
| $\cos(2x)$ | `cos(2*x)` |
| $e$ og $e^x$ | `e` eller `E` og `e^x` eller `exp(x)` |
| $\ln(x)$ | `ln(x)` |
| $\lvert x\rvert$ | `Abs(x)` |

**Hvor slutter nevneren?** Uttrykket `1/2*x` betyr $\frac{1}{2}x$. Skal hele $2x$ stå under brøkstreken, skriver du `1/(2*x)`. Sett også parentes rundt en sum som skal opphøyes i en potens, for eksempel `(x+1)^2`.

**Skal svaret være eksakt?** Behold brøker, røtter og `pi`. Skriver du `0.33`, har du rundet av $1/3$. Følg oppgaveteksten når den ber om en bestemt form eller et bestemt antall desimaler.

### Hva er forskjellen fra Python?

Svarfeltet bruker matematiske uttrykk som tolkes av SymPy. Bruk bokstavene fra oppgaven og skriv funksjoner med parenteser. Et gangetegn gjør det tydelig hvilke faktorer du mener, særlig i uttrykk som `x*y` og `x*sin(x)`. Vinkler måles i radianer.

I et [Python-vindu](#run) skriver du programkode. Der må du bruke `**` for potens og `*` for multiplikasjon. Tegnet `^` har en annen betydning i Python. Hvis du har kjørt `import numpy as np`, kan du skrive `np.sqrt(1+x**2)` i Python. I svarfeltet skriver du `sqrt(1+x^2)`.
