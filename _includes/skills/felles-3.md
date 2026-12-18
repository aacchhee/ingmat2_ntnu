### Kritiske punkt og optimering

Hver oppgave kjøres for seg. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Skriv funksjonen selv**

#### 1. Finn minimumspunktet

Skriv `bunn(a, b)` som returnerer koordinatparet der $f(x,y)=(x-a)^2+(y+b)^2$ er minst.

```{py-exercise}
#| label: felles-3-bunn
#| caption: Finn minimumspunktet
#| task: Skriv bunn(a, b) som returnerer koordinatparet der f(x,y)=(x-a)^2+(y+b)^2 er minst.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (2, -3))))(bunn(2, 3)), "Finn punktet der begge parentesene er null."
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-1, 4))))(bunn(-1, -4)), "Finn punktet der begge parentesene er null."
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, -2))))(bunn(0, 2)), "Finn punktet der begge parentesene er null."

## RIGHT ##
def bunn(a, b):
    return (a, -b)

## WRONG ##
def bunn(a, b):
    return (a, b)
```

#### 2. Determinanten til hessematrisen

Hessematrisen har $a$ og $c$ på diagonalen og $b$ begge andre steder. Skriv `determinant(a, b, c)` som returnerer determinanten.

```{py-exercise}
#| label: felles-3-determinant
#| caption: Determinanten til hessematrisen
#| task: Hessematrisen har a og c på diagonalen og b begge andre steder. Skriv determinant(a, b, c) som returnerer determinanten.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (6)) < 1e-8)(determinant(2, 0, 3)), "Trekk fra produktet av de to like elementene utenfor diagonalen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(determinant(1, 2, 1)), "Trekk fra produktet av de to like elementene utenfor diagonalen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(determinant(-2, -3, -4)), "Trekk fra produktet av de to like elementene utenfor diagonalen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(determinant(4, 2, 1)), "Trekk fra produktet av de to like elementene utenfor diagonalen."

## RIGHT ##
def determinant(a, b, c):
    return a*c - b**2

## WRONG ##
def determinant(a, b, c):
    return a*c - b
```

#### 3. Klassifiser det kritiske punktet

I et kritisk punkt er Hessematrisen diagonal med to tall $a,c$ som ikke er null. Skriv `type_punkt(a, c)` som returnerer teksten `"min"`, `"maks"` eller `"sadel"`.

```{py-exercise}
#| label: felles-3-type-punkt
#| caption: Klassifiser det kritiske punktet
#| task: I et kritisk punkt er Hessematrisen diagonal med to tall a,c som ikke er null. Skriv type_punkt(a, c) som returnerer teksten "min", "maks" eller "sadel".
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: resultat == 'min')(type_punkt(2, 3)), "Ulike fortegn betyr at flaten krummer hver sin vei."
assert (lambda resultat: resultat == 'maks')(type_punkt(-1, -2)), "Ulike fortegn betyr at flaten krummer hver sin vei."
assert (lambda resultat: resultat == 'sadel')(type_punkt(1, -2)), "Ulike fortegn betyr at flaten krummer hver sin vei."
assert (lambda resultat: resultat == 'sadel')(type_punkt(-3, 2)), "Ulike fortegn betyr at flaten krummer hver sin vei."

## RIGHT ##
def type_punkt(a, c):
    if a*c < 0:
        return "sadel"
    return "min" if a > 0 else "maks"

## WRONG ##
def type_punkt(a, c):
    return "min" if a > 0 else "maks"
```

**Oppgave 4–5 · Prøv startkoden og endre den**

#### 4. Ta med randen

Koden sammenligner to endepunktsverdier. Endre den så den også tar med verdien i et indre kritisk punkt og returnerer den minste av alle tre.

```{py-exercise}
#| label: felles-3-minste
#| caption: Ta med randen
#| task: Endre funksjonen minste(indre, venstre, hoyre). Koden sammenligner to endepunktsverdier. Endre den så den også tar med verdien i et indre kritisk punkt og returnerer den minste av alle tre.
#| show-test-hints: true
def minste(indre, venstre, hoyre):
    return min(venstre, hoyre)

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(minste(1, 4, 5)), "Alle tre funksjonsverdiene må være med i sammenligningen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(minste(2, -3, 1)), "Alle tre funksjonsverdiene må være med i sammenligningen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(minste(5, 2, 0)), "Alle tre funksjonsverdiene må være med i sammenligningen."

## RIGHT ##
def minste(indre, venstre, hoyre):
    return min(indre, venstre, hoyre)

## WRONG ##
def minste(indre, venstre, hoyre):
    return min(venstre, hoyre)
```

#### 5. Fra to til tre variabler

Koden gir $x^2+y^2$. Legg til bidraget fra den tredje variabelen slik at funksjonen gir $x^2+y^2+z^2$.

```{py-exercise}
#| label: felles-3-verdi
#| caption: Fra to til tre variabler
#| task: Endre funksjonen verdi(x, y, z). Koden gir x^2+y^2. Legg til bidraget fra den tredje variabelen slik at funksjonen gir x^2+y^2+z^2.
#| show-test-hints: true
def verdi(x, y, z):
    return x*x + y*y

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(verdi(0, 0, 2)), "Prøv et punkt på z-aksen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (14)) < 1e-8)(verdi(1, 2, -3)), "Prøv et punkt på z-aksen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (13)) < 1e-8)(verdi(-2, 3, 0)), "Prøv et punkt på z-aksen."

## RIGHT ##
def verdi(x, y, z):
    return x*x + y*y + z*z

## WRONG ##
def verdi(x, y, z):
    return x*x + y*y
```
