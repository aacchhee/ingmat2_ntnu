### Lineære og ikke-lineære ligninger

Vi skriver $f_x$ for den partiellderiverte $\frac{\partial f}{\partial x}$. Deriverer vi først med hensyn på $y$ og så med hensyn på $x$, får vi $f_{yx}=\frac{\partial^2 f}{\partial x\partial y}$.

En generell partiell differensialligning for $u(x,y)$ har formen

$$
F(x,y,u,u_x,u_y,u_{xx},u_{xy},u_{yy},\ldots) = 0.
$$

Ligningen er **lineær** hvis vi kan skrive den som en lineær kombinasjon av $u$ og de deriverte av $u$ lik en gitt funksjon $r$,
$$
f(x,y)u + g(x,y)u_x + h(x,y)u_y + \ldots = r(x,y).
$$

Koeffisientene $f,g,h,\ldots$ og høyresiden $r$ kan avhenge av $x$ og $y$. De må være uavhengige av $u$ og de deriverte av $u$. Hvis $r=0$ overalt, kalles den lineære ligningen **homogen**.

Den høyeste deriverte som inngår, bestemmer **ordenen**. Ligningen
$$
f(x,y)u + g(x,y)u_x + h(x,y)u_y = 0
$$

er **førsteordens** når minst ett av leddene med $u_x$ og $u_y$ er med.

En ligning
$$
f(x,y)u + g(x,y)u_x + h(x,y)u_{yy} = 0
$$

er **andreordens** når leddet med $u_{yy}$ er med.

### Betydningen av linearitet

[ikke pensum]

Hvis $u$ og $v$ løser den samme homogene lineære ligningen, er også $2u+3v$ en løsning. Prøv å sette inn denne kombinasjonen i $u_x=u_y$. Hva skjer hvis høyresiden i stedet er $u_y+1$?
