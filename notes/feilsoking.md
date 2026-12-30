# Feilsøkingsoppgavene: feil og retting

Denne filen publiseres ikke. Den ligger utenfor `modules/` og `_includes/`, så verken
`quarto preview` eller emnebyggene leser den. Studentene ser bare startkoden med feilen.

Hver oppgave er det siste kodevinduet i **Basic python**, under en egen
overskrift om feilsøking. Etiketten slutter på `-debug`. Tabellen lenker til fanefilen.
Programmet kjører uten feilmelding, men gir feil resultat. Rettingen er én endring i koden.
Kontroller en endret oppgave slik: kjør vinduet og se at resultatet er feil, gjør rettingen
under og kjør igjen. Da skal resultatet i siste kolonne komme. Endrer du en oppgave,
oppdaterer du tabellen her.

## Fellesmodul · Gjøvik (`felles/g` og `felles/g2024`)

De samme rettingene gjelder i [IMAG2024](../_includes/felles/g2024/).

| Fane | Feilen slik den står | Rettingen | Etter rettingen |
| --- | --- | --- | --- |
| [felles/g/01-surfaces/05-basic-python.md](../_includes/felles/g/01-surfaces/05-basic-python.md) | `print(x, y, mal(y, x))` | `print(x, y, mal(x, y))` | «1 1 2 / 1 2 3 / 2 1 5» |
| [felles/g/02-partials/07-basic-python.md](../_includes/felles/g/02-partials/07-basic-python.md) | `lengde = vx**2 + vy**2` | `lengde = (vx**2 + vy**2)**0.5` | «5.0 / 5.0» |
| [felles/g/03-extrema/06-basic-python.md](../_includes/felles/g/03-extrema/06-basic-python.md) | `delta = a*c - b` | `delta = a*c - b**2` | «Sadelpunkt» |
| [felles/g/04-taylor/05-basic-python.md](../_includes/felles/g/04-taylor/05-basic-python.md) | `h = x` | `h = x - 1` | «1.0 0.0 / 1.1 0.095 / 0.9 -0.105» |

## PDE · Ålesund og Trondheim (`pde/at`)

| Fane | Feilen slik den står | Rettingen | Etter rettingen |
| --- | --- | --- | --- |
| [pde/at/01-solutions/05-basic-python.md](../_includes/pde/at/01-solutions/05-basic-python.md) | `u = np.exp(-(x - 2*t)**2)` | `u = np.exp(-(x + 2*t)**2)` | `bolgetopp(0.5)` gir −1 og `bolgetopp(0.25)` gir −0.5 |
| [pde/at/02-grid/05-basic-python.md](../_includes/pde/at/02-grid/05-basic-python.md) | `uy = (u[2:, 1:-1] - u[:-2, 1:-1]) / (2*dx)` | `uy = (u[2:, 1:-1] - u[:-2, 1:-1]) / (2*dy)` | `sjekk_stigning(21, 41)` og `sjekk_stigning(41, 21)` gir tilnærmet 0 (med lik avstand, 21 og 21, synes ikke feilen) |
| [pde/at/03-transport/04-basic-python.md](../_includes/pde/at/03-transport/04-basic-python.md) | `ny[-1] = 0` og `ny[0] = n * dt` | `ny[-1] = n * dt` | `signal_midt(60)` gir 0.1, og utskriften blir «Venstre og høyre ende: 0.0 0.6» |
| [pde/at/04-waves/06-basic-python.md](../_includes/pde/at/04-waves/06-basic-python.md) | `return u**2` | `return u**2 / 2` | `sjokkposisjon(100)` gir 0.2 og `sjokkposisjon(50)` gir 0.1 (±0.02) |
| [pde/at/05-poisson1d/05-basic-python.md](../_includes/pde/at/05-poisson1d/05-basic-python.md) | `rhs[0] += a` | `rhs[0] -= a` | `feil_kurve(9)` og `feil_kurve(19)` gir 0 |
| [pde/at/06-heat1d/05-basic-python.md](../_includes/pde/at/06-heat1d/05-basic-python.md) | `r = dt / dx` | `r = dt / dx**2` | `stav_midt(20)` og `stav_midt(40)` gir e^(−0,1π²) ≈ 0.373 (±0.002) |
| [pde/at/07-poisson2d/05-basic-python.md](../_includes/pde/at/07-poisson2d/05-basic-python.md) | `vy = vx` | `vy = 1 / (y[1] - y[0])**2` | `feil_rutenett(10, 5)` og `feil_rutenett(5, 10)` gir tilnærmet 0 (med lik avstand synes ikke feilen) |
| [pde/at/08-heat2d/04-basic-python.md](../_includes/pde/at/08-heat2d/04-basic-python.md) | `ny = np.zeros_like(u)` | `ny = u.copy()` | `plate_endring(1)` og `plate_endring(50)` gir 0 |

## PDE · IMAG2022 og IMAG2023 (`pde/g`)

| Fane | Feilen slik den står | Rettingen | Etter rettingen |
| --- | --- | --- | --- |
| [pde/g/01-readings/06-basic-python.md](../_includes/pde/g/01-readings/06-basic-python.md) | `print(tid, tabell[sted][tid])` | `print(tid, tabell[tid][sted])` | «0 20 / 1 30 / 2 35» |
| [pde/g/02-grid/06-basic-python.md](../_includes/pde/g/02-grid/06-basic-python.md) | `verdi = (venstre - 2*midtverdi + hoyre)/h` | `verdi = (venstre - 2*midtverdi + hoyre)/h**2` | «1 2.0 / 0.5 2.0 / 0.25 2.0» |
| [pde/g/03-plate/06-basic-python.md](../_includes/pde/g/03-plate/06-basic-python.md) | `A = [[4, 1], [-1, 4]]` | `A = [[4, -1], [-1, 4]]` | «44.0 41.0» |
| [pde/g/04-rod/06-basic-python.md](../_includes/pde/g/04-rod/06-basic-python.md) | `neste[i] = u[i] + 0.25*(neste[i-1]-2*u[i]+u[i+1])` | `neste[i] = u[i] + 0.25*(u[i-1]-2*u[i]+u[i+1])` | «[20, 35.0, 50.0, 35.0, 20]» |
| [pde/g/05-flow/06-basic-python.md](../_includes/pde/g/05-flow/06-basic-python.md) | `u = [0] + u[:-1]` | `u = u[1:] + [0]` | «Steg 3 [1, 0, 0, 0, 0] / Steg 4 [0, 0, 0, 0, 0]» |
| [pde/g/06-string/06-basic-python.md](../_includes/pde/g/06-string/06-basic-python.md) | `ny[i] = u[i-1] + u[i+1] + forrige[i]` | `ny[i] = u[i-1] + u[i+1] - forrige[i]` | «Steg 4 [0, 0, -2, 0, 0]» |

## PDE · IMAG2024 (`pde/g2024`)

| Fane | Feilen slik den står | Rettingen | Etter rettingen |
| --- | --- | --- | --- |
| [pde/g2024/01-readings/06-basic-python.md](../_includes/pde/g2024/01-readings/06-basic-python.md) | `print(tid, tabell[sted][tid])` | `print(tid, tabell[tid][sted])` | «0 20 / 1 30 / 2 35» |
| [pde/g2024/02-grid/06-basic-python.md](../_includes/pde/g2024/02-grid/06-basic-python.md) | `verdi = (venstre - 2*midtverdi + hoyre)/h` | `verdi = (venstre - 2*midtverdi + hoyre)/h**2` | «1 2.0 / 0.5 2.0 / 0.25 2.0» |
| [pde/g2024/03-plate/06-basic-python.md](../_includes/pde/g2024/03-plate/06-basic-python.md) | `A = [[4, 1], [-1, 4]]` | `A = [[4, -1], [-1, 4]]` | «44.0 41.0» |
| [pde/g2024/04-rod/06-basic-python.md](../_includes/pde/g2024/04-rod/06-basic-python.md) | `neste[i] = u[i] + 0.25*(neste[i-1]-2*u[i]+u[i+1])` | `neste[i] = u[i] + 0.25*(u[i-1]-2*u[i]+u[i+1])` | «[20, 35.0, 50.0, 35.0, 20]» |
| [pde/g2024/05-flow/06-basic-python.md](../_includes/pde/g2024/05-flow/06-basic-python.md) | `u = [0] + u[:-1]` | `u = u[1:] + [0]` | «Steg 3 [1, 0, 0, 0, 0] / Steg 4 [0, 0, 0, 0, 0]» |
| [pde/g2024/06-string/06-basic-python.md](../_includes/pde/g2024/06-string/06-basic-python.md) | `ny[i] = u[i-1] + u[i+1] + forrige[i]` | `ny[i] = u[i-1] + u[i+1] - forrige[i]` | «Steg 4 [0, 0, -2, 0, 0]» |

## Fourieranalyse, alle studiesteder (`fourier/at`)

| Fane | Feilen slik den står | Rettingen | Etter rettingen |
| --- | --- | --- | --- |
| [fourier/at/01-series/07-basic-python.md](../_includes/fourier/at/01-series/07-basic-python.md) | `return np.mean(spenning*bolge)` | `return 2*np.mean(spenning*bolge)` | «Fra bølgene: 0.6805» |
| [fourier/at/02-modes/07-basic-python.md](../_includes/fourier/at/02-modes/07-basic-python.md) | `integral = a*np.mean(g*np.cos(k*x))` | `integral = a*np.mean(g*np.sin(k*x))` | «1 -3.0» |
| [fourier/at/03-spectrum/07-basic-python.md](../_includes/fourier/at/03-spectrum/07-basic-python.md) | `hoyde = 2*grense*np.mean(spekter*np.exp(1j*omega*tidspunkt))` | `hoyde = 2*grense*np.mean(spekter*np.exp(1j*omega*tidspunkt))/(2*np.pi)` | «Tid 0   Verdi 1.0 / Tid 0.5   Verdi 1.0 / Tid 1   Verdi 0.5 / Tid 2   Verdi 0.0» |
| [fourier/at/04-convolution/07-basic-python.md](../_includes/fourier/at/04-convolution/07-basic-python.md) | `bidragene = impulsrespons(stottider - lesetid)` | `bidragene = impulsrespons(lesetid - stottider)` | «Tid 1   Avlesning 0.865 / Tid 2   Avlesning 0.318» |
| [fourier/at/05-fft/07-basic-python.md](../_includes/fourier/at/05-fft/07-basic-python.md) | `hz = np.fft.fftfreq(N, d=1/N)` | `hz = np.fft.fftfreq(N, d=1/rate)` | «Topp ved 440 Hz med høyde 0.5» |

## Laplace · Gjøvik (`laplace/g`)

| Fane | Feilen slik den står | Rettingen | Etter rettingen |
| --- | --- | --- | --- |
| [laplace/g/01-transform/05-basic-python.md](../_includes/laplace/g/01-transform/05-basic-python.md) | `return rampe_transform(s + d)` | `return np.exp(-s*d) * rampe_transform(s)` | «s = 0.5: F(s) = 2.837 / s = 1: F(s) = 1.547 / s = 2: F(s) = 0.615» |
| [laplace/g/02-rules/05-basic-python.md](../_includes/laplace/g/02-rules/05-basic-python.md) | `return np.exp(-d*s) / s**2` | `return np.exp(-d*s) * (1/s**2 + d/s)` | «s = 0.001: F(s) = 7.479» |
| [laplace/g/03-inverse/05-basic-python.md](../_includes/laplace/g/03-inverse/05-basic-python.md) | `s = p` | `s = -p` | «y(0) = 2.0 / y'(0) = -1.0» |
| [laplace/g/04-impulse/05-basic-python.md](../_includes/laplace/g/04-impulse/05-basic-python.md) | `startverdi = 1` | `startverdi = 0` | «s = 1: fra regelen 1.494, fra hoppene 1.494» |
| [laplace/g/05-response/05-basic-python.md](../_includes/laplace/g/05-response/05-basic-python.md) | `s = w` | `s = 1j*w` | «ω = 1: K = 2.00, fase = -53.1 grader / ω = 2: K = 1.25, fase = -90.0 grader» |
| [laplace/g/06-filters/05-basic-python.md](../_includes/laplace/g/06-filters/05-basic-python.md) | `C = 1/(knekk*R)` | `C = 1/(2*knekk*R)` | «1000 rad/s: -6.02 dB» |

## Optimering · Gjøvik (`optimisation/g`)

| Fane | Feilen slik den står | Rettingen | Etter rettingen |
| --- | --- | --- | --- |
| [optimisation/g/01-search/05-basic-python.md](../_includes/optimisation/g/01-search/05-basic-python.md) | `best = 0` | `best = flyttet_skal(-1, -1)` | «Minste verdi: 4.0» |
| [optimisation/g/02-descent/06-basic-python.md](../_includes/optimisation/g/02-descent/06-basic-python.md) | `if hoyde(x, y) < tol:` | `if gradientlengde < tol:` | «Stopper etter 10 steg» |
| [optimisation/g/03-fit/04-basic-python.md](../_includes/optimisation/g/03-fit/04-basic-python.md) | `[sum(t), 1]]` | `[sum(t), len(t)]]` | «a og b: 0.5 0.5 / Kvadratsum: 1.5» |
| [optimisation/g/04-models/04-basic-python.md](../_includes/optimisation/g/04-models/04-basic-python.md) | `return sum(avvikene)` | `return sum(avvikene**2)` | «Beste rate: 0.1 / Kvadratsum: 0.54» |
| [optimisation/g/05-constraints/05-basic-python.md](../_includes/optimisation/g/05-constraints/05-basic-python.md) | `vx, vy = 1, 1` | `vx, vy = 1, -1` | «Punkt 0 2   Endringsrate -4 / Punkt 1 1   Endringsrate 0» |
| [optimisation/g/06-linear/05-basic-python.md](../_includes/optimisation/g/06-linear/05-basic-python.md) | `A_ub=[[1, 20], [1, 12]],` | `A_ub=[[1, 1], [20, 12]],` | «Kasser med ølglass og champagneglass 45 75 / Største inntekt i kr 2625» |
| [optimisation/g/07-dual/04-basic-python.md](../_includes/optimisation/g/07-dual/04-basic-python.md) | `u, v = np.linalg.lstsq(bruk, inntekt_kasse, rcond=None)[0]` | `u, v = np.linalg.lstsq(bruk.T, inntekt_kasse, rcond=None)[0]` | «Pris per plass i kr 12.5 / Pris per kg plast i kr 0.625 / Tilbud for alle ressursene i kr 2625.0» |

## Diskret matematikk · IMAG2024 (`discrete/g2024`)

| Fane | Feilen slik den står | Rettingen | Etter rettingen |
| --- | --- | --- | --- |
| [discrete/g2024/01-sets/06-basic-python.md](../_includes/discrete/g2024/01-sets/06-basic-python.md) | `len(numre)` | `len(set(numre))` | 2 |
| [discrete/g2024/02-logic/06-basic-python.md](../_includes/discrete/g2024/02-logic/06-basic-python.md) | `p and q` | `p == q` | True |
| [discrete/g2024/03-proof/06-basic-python.md](../_includes/discrete/g2024/03-proof/06-basic-python.md) | `range(1, 5)` | `range(1, 6)` | False |
| [discrete/g2024/04-periods/06-basic-python.md](../_includes/discrete/g2024/04-periods/06-basic-python.md) | `print(a * b)` | `print(a * b // gcd(a, b))` | 24 |
| [discrete/g2024/05-graphs/06-basic-python.md](../_includes/discrete/g2024/05-graphs/06-basic-python.md) | `ko.pop()` | `ko.pop(0)` | B |
