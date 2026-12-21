Denne siden er en **mini-IDE** for Python som kjører direkte i nettleseren ved hjelp av **Pyodide**.
Her kan du skrive, endre og kjøre kode uten å installere noe lokalt.

---

### Slik bruker du kodevinduet

- Velg **Kjør koden** eller trykk **Shift + Enter** for å kjøre et kodevindu.
- Velg **+ Kodeblokk** for å prøve en idé i et nytt vindu.
- På små skjermer vises **+** for ny kodeblokk og en snakkeboble for KI-tilbakemelding. Tannhjulet ved siden av snakkeboblen åpner KI-innstillingene. Under **•••** finner du blant annet kopiering, lagringsstatus og tilbakestilling.
- Velg **Stopp** for å avbryte en beregning. Hvis Python starter på nytt, må du kjøre koden som lager variablene på nytt. Teksten du har skrevet, blir stående.

Eksemplene på én side deler variabler og funksjoner. Du kan starte i hvilken som helst fane. Kjør kodevinduene i fanen ovenfra og ned, også når du kommer tilbake fra en annen fane eller starter Python på nytt. Hvis du endrer en verdi, må du også kjøre vinduene som bruker verdien.

---

### Eksempel – grafen til sinusfunksjonen

```{.pyodide-python}
#| label: guide-python-sine-graph
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2*np.pi, 200)
y = np.sin(x)

plt.plot(x, y)
plt.xlabel("x")
plt.ylabel("y")
plt.show()
```

---

### Arbeid med figurer

Avslutt med `plt.show()` for å vise figuren. Du kan laste den ned under plottet. Prøv å endre funksjonen i eksempelet og kjør koden igjen.
