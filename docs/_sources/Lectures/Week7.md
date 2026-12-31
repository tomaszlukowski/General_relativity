# Week 7

## Schwarzschild Spacetimes

Last time we argued that the equation of motion for the gravitational field in a vacuum spacetime should be

$$
R_{\mu\nu}=0\,.
$$

Consider the static gravitational field around a spherically symmetric object:

```{image} Week7_pictures/week7_picture1.png
:class: bg-primary mb-1
:width: 400px
:align: center
```

```{admonition} Birkhoff's theorem
:class: tip
- Any spherically symmetric vacuum solution of Einstein's equations must be
  - static,
  - asymptotically flat (i.e. becomes Minkowski at spatial infinity).
- The unique solution is the Schwarzschild solution:

$$
ds^2=-\left(1-\frac{2M}{r}\right)dt^2+\frac{dr^2}{1-\frac{2M}{r}}+r^2(d\theta^2+\sin^2\theta d\phi^2)\,.
$$
```

Note the following properties of this solution:
- At fixed $t$ and $r$ (i.e. $dt=dr=0$) we have

$$
ds^2=r^2(d\theta^2+\sin^2\theta d\phi^2)\,,
$$

as we move in the $\theta$ and $\phi$ directions. This gives the *normal* geometry of a two-sphere of radius $r$ in spherical coordinates $(\theta,\phi)$:

```{image} Week7_pictures/week7_picture2.png
:class: bg-primary mb-1
:width: 400px
:align: center
```

- One can show that for $r\gg 2M$, if we introduce a new coordinate $\bar{r}=r-M$, then

$$
ds^2=-(1+2\phi)dt^2+(1-2\phi)d\vec{x}^2\,,
$$

with $\phi=-\frac{M}{r}$. This is the Newtonian limit metric for the gravitational field $\phi=-\frac{M}{r}$ around a spherically symmetric object of mass $M$!

```{important}
We identify $M$ with the mass of the spherically symmetric object.
```

- The solution is valid in the vacuum region around the object of mass $M$ (a different solution is needed inside it, depending on the mass distribution).
- Usually the object itself extends beyond $r=2M$ (left figure):

```{image} Week7_pictures/week7_picture3.png
:class: bg-primary mb-1
:width: 400px
:align: center
```

But it can happen that all of the matter is contained inside the two-sphere radius $r=2M$ (right figure). the solution should then remain valid right up to $r=2M$ and beyond. Clearly something interesting happens at $r=2M$ (called the **Schwarzschild radius** of the object)!

- As $r\to \infty$, we have $ds^2\approx -dt^2+d\vec{x}^2$. This means that this is asymptotically flat solution. Moreover, for $r>2M$ we have $\frac{dr^2}{1-\frac{2M}{r}}>dr^2$. This means that the physical distances between spheres at $r$ and $r+\delta r$ is slightly greater than $\delta r$ (much greater as $r\to 2M$). Physical distance from $r=2M$ to $r=r_0>2M$ is finite though:

$$
\begin{align*}
\int ds&=\int_{r=2M}^{r=r_0}\frac{dr}{\sqrt{1-\frac{2M}{r}}}=\int_{u=0}^{u=u_0}\sqrt{1+\frac{2M}{u}}du\\&\approx \int_{u=0}^{u=u_0}\sqrt{\frac{2M}{u}}du\approx 2\sqrt{2M}[u^{\frac{1}{2}}]_0^{u_0}\approx 2\sqrt{2M}\sqrt{r_0-2M}\,,
\end{align*}
$$

where $u=r-2M$ and the approximation is valid for $r_0$ close to $2M$.

- It is a stationary spacetime since $g_{\mu\nu}$ has no explicit $t$-dependence. This means that flight-times of light signals will be independent of when they are sent. Also there is no $g_{tr}$, $g_{t\theta}$ or $g_{t\phi}$ element in the metric.
- It is also symmetric if reverse time $t\to -t$. This means that flight times are independent of the direction around a loop. This means that the Schwarzschild solution is **static**.

## Frequency shifts (revisited)

Consider two fixed observers, one vertically above the other, held in place by rocket engines.

```{image} Week7_pictures/week7_picture4.png
:class: bg-primary mb-1
:width: 400px
:align: center
```

Then we write the four velocity:

$$
v^\mu=\left(\frac{dx^\mu}{d\tau}\right)=\left(\frac{dt}{d\tau},\frac{dr}{d\tau},\frac{d\theta}{d\tau},\frac{d\phi}{d\tau}\right)=(\dot{t},\dot{r},\dot{\theta},\dot{\phi})\,.
$$

For these observers, $r$, $\theta$ and $\phi$ are constant. We can then find $\dot{t}$ using $g_{\mu\nu}v^\mu v^\nu=-1$:

$$
\boxed{g_{\mu\nu}v^\mu v^\nu=g_{tt}v^t v^t=-\left(1-\frac{2M}{r}\right)\dot{t}^2=-1}\quad \Rightarrow \quad \boxed{\dot{t}=\left(1-\frac{2M}{r}\right)^{-\frac{1}{2}}}
$$

A proper time interval $\Delta \tau_1$ for the observer fixed at $r=r_1$ is related to the coordinate time interval $\Delta t_1$ by

$$
\frac{\Delta t_1}{\Delta\tau_1}=\left(1-\frac{2M}{r_1}\right)^{-\frac{1}{2}}\,.
$$

Similarly for the observer at $r=r_2$:

$$
\frac{\Delta t_2}{\Delta\tau_2}=\left(1-\frac{2M}{r_2}\right)^{-\frac{1}{2}}\,.
$$

Suppose that the observer at $r=r_1$ sends a pulse of light towards the observer at $r=r_2$ at time intervals $\Delta \tau_1$ according to their clock (i.e proper time). The coordinate time interval is $\Delta t_1=\left(1-\frac{2M}{r_1}\right)^{-\frac{1}{2}}\Delta\tau_1$.


As Schwarzschild is static, the flight time is the same whenever the signal is sent.

```{image} Week7_pictures/week7_picture5.png
:class: bg-primary mb-1
:width: 400px
:align: center
```

The difference in the coordinate times of arrival for the two signals at $r=r_2$ will also be $\Delta t_2=\Delta t_1=\Delta t$. Then

$$
\Delta \tau_2=\left(1-\frac{2M}{r_2}\right)^{\frac{1}{2}}\Delta t_2=\left(1-\frac{2M}{r_2}\right)^{\frac{1}{2}}\Delta t_1=\left(1-\frac{2M}{r_2}\right)^{\frac{1}{2}} \left(1-\frac{2M}{r_1}\right)^{-\frac{1}{2}}\Delta\tau_1\,.
$$

If the two pulses were actually two crests of a light wave, the frequency observed by each observer would be $\nu=\frac{1}{\Delta \tau}$ and we would have

$$
\frac{\nu_1}{\nu_2}=\frac{\Delta \tau_2}{\Delta \tau_1}=\frac{\left(1-\frac{2M}{r_2}\right)^{\frac{1}{2}}}{\left(1-\frac{2M}{r_1}\right)^{\frac{1}{2}}}\,.
$$

Important comments:
- If $r_2>r_1$ then $\nu_2=\frac{\left(1-\frac{2M}{r_1}\right)^{\frac{1}{2}}}{\left(1-\frac{2M}{r_2}\right)^{\frac{1}{2}}}\nu_1<\nu_1$. This means that the observed frequency is **red-shifted** as the photon climbs out of the field.
- If $r_2=\infty$ then $\nu_2=\left(1-\frac{2M}{r_1}\right)^{\frac{1}{2}}\nu_1$. So if $r_1\to 2M$ then $\nu_2\to 0$. Equivalently, as $r_1\to 2M$, the observed time between the pulses received $\Delta \tau_2\to\infty$. This means that a probe at $r=2M+\epsilon$ will appear to be in slow motion to a far away observer. It will appear to freeze in time at $r=2M$!

## Infalling observer

Consider a probe falling radially into the field ($d\theta=d\phi=0$).

```{image} Week7_pictures/week7_picture6.png
:class: bg-primary mb-1
:width: 400px
:align: center
```

The probe follows a timelike geodesic: $t=t(\tau), r=r(\tau)$. This means that $L=-1$ where $L$ is the Lagrangian:

$$
L=-\left(1-\frac{2M}{r}\right)\dot{t}^2+\frac{\dot{r}^2}{1-\frac{2M}{r}}\,.
$$

Our strategy is to:
- use Euler-Lagrange equations for $t$
- use $L=-1$

Euler-Lagrange equations for $t$:

$$
\boxed{\frac{d}{d\tau}\left(\frac{\partial L}{\partial \dot{t}}\right)=\frac{\partial L}{\partial t}}\quad\Rightarrow\quad \boxed{\frac{d}{d\tau}\left(-2\left(1-\frac{2M}{r}\right)\dot{t}\right)=0}\quad\Rightarrow\quad \boxed{\left(1-\frac{2M}{r}\right)\dot{t}=E=const}\,.
$$

Since $L=-1$ then

$$
\boxed{-\left(1-\frac{2M}{r}\right)^2\dot{t}^2+\dot{r}^2=-\left(1-\frac{2M}{r}\right)}\quad\Rightarrow\quad \boxed{\dot{r}^2=E^2-1+\frac{2M}{r}}
$$

Let the motion be such that $\dot{r}\to 0$ as $r\to\infty$, i.e. $E=1$. Then

$$
\boxed{\dot{r}^2=\frac{2M}{r}}\quad\Rightarrow\quad \dot{r}=-\sqrt{\frac{2M}{r}}\quad\Rightarrow\quad \boxed{\sqrt{r}dr=-\sqrt{2M}d\tau}
$$

Say that $\tau=\tau_0$ at $r=r_0$ (some arbitrary point). Then

$$
\int_{r_0}^{r_1}\sqrt{r}dr=-\sqrt{2M}\int_{\tau_0}^{\tau_1}d\tau
$$

that implies

$$
\boxed{\frac{2}{3}\left(r_1^{\frac{3}{2}}-r_0^{\frac{3}{2}}\right)=-\sqrt{2M}(\tau_1-\tau_0)=-\sqrt{2M}\Delta\tau}\quad\Rightarrow\quad\boxed{ \Delta\tau=\frac{\sqrt{2}}{3\sqrt{M}}\left(r_0^{\frac{3}{2}}-r_1^{\frac{3}{2}}\right)}
$$

This means that proper time experienced by probe to hit $r_1=2M$ is **finite**!

What about the coordinate time $\Delta t$? ($\Delta t$ is the time interval as seen by an observer watching from $r=\infty$).

In this case (recall that we set $E=1$):

$$
\frac{dr}{d\tau}=\frac{dr}{dt}\frac{dt}{d\tau}=\frac{dr}{dt}\dot{t}=\frac{1}{1-\frac{2M}{r}}\frac{dr}{dt}\,.
$$

Since $\sqrt{r}\frac{dr}{d\tau}=-\sqrt{2M}$ then $\frac{\sqrt{r}}{1-\frac{2M}{r}}\frac{dr}{dt}=-\sqrt{2M}$. This equation is harder to integrate, but we are only interested in the qualitative result here. Let $r=2M+\epsilon$, then $dr=d\epsilon$ and we have

$$
1-\frac{2M}{r}=\frac{\epsilon}{r}\approx \frac{\epsilon}{2M\left(1+\frac{\epsilon}{2M}\right)}\approx \frac{\epsilon}{2M}\,.
$$

With this approximation we have

$$
\frac{\sqrt{r}}{1-\frac{2M}{r}}\frac{dr}{dt}\approx \sqrt{2M+\epsilon}\left(\frac{\epsilon}{2M}\right)^{-1}\frac{d\epsilon}{dt}\approx \frac{2M\sqrt{2M}}{\epsilon}\frac{d\epsilon}{dt}\,,
$$

so the equation becomes

$$
\frac{d\epsilon}{\epsilon}\approx -\frac{dt}{2M}\,.
$$

If the start of the trajectory is at $\epsilon=\epsilon_0$ at $t=t_0$, and the end is at $\epsilon=\epsilon_1$ at $t=t_1$ then

$$
\boxed{\int_{\epsilon_0}^{\epsilon_1}\frac{d\epsilon}{\epsilon}\approx -\frac{1}{2M}\int_{t=t_0}^{t=t_1}dt}\quad\Rightarrow\quad \boxed{\log(\epsilon_1)-\log(\epsilon_0)\approx -\frac{t_1-t_0}{2M}=-\frac{\Delta t}{2M}}\,,
$$

and finally

$$
\Delta t=2M\left[\log\epsilon_0-\log\epsilon_1\right]\,.
$$

This means that $\Delta t\to\infty$ as $\epsilon_1\to 0$.

```{important}
It takes $\infty$ coordinate time to reach $r=2M$.
```

## Crossing the horizon

We found that a falling probe reaches $r=2M$ in a finite proper time $\Delta\tau$, but at infinite coordinate time $t$. This suggests that there is nothing wrong with the spacetime at $r=2M$, and that the problem is in our choice of the coordinate $t$. We will now find better coordinates.

### Eddington-Finkelstein coordinates

Radial null geodesics have $ds^2=0$ and $d\theta=d\phi=0$, so

$$
\boxed{\left(1-\frac{2M}{r}\right)dt^2=\frac{dr^2}{1-\frac{2M}{r}}}\quad\Rightarrow\quad\boxed{dt=\pm\frac{dr}{1-\frac{2M}{r}}=\pm dr_\star}\,,
$$

where we introduced the **tortoise coordinate**

$$
r_\star=r+2M\log\left|\frac{r}{2M}-1\right|\,.
$$

Ingoing light rays have $t+r_\star=const$. We therefore use $v=t+r_\star$ as a new coordinate instead of $t$. Substituting $dt=dv-\frac{dr}{1-\frac{2M}{r}}$ into the Schwarzschild metric we find

$$
ds^2=-\left(1-\frac{2M}{r}\right)dv^2+2\,dv\,dr+r^2(d\theta^2+\sin^2\theta d\phi^2)\,.
$$

These are the **ingoing Eddington-Finkelstein coordinates**. All components of the metric are finite at $r=2M$, and $\det g_{\mu\nu}=-r^4\sin^2\theta$ does not vanish there, so the inverse metric is finite too.

```{important}
The singularity of the Schwarzschild metric at $r=2M$ is only a **coordinate singularity**. The metric can be extended smoothly to $0<r<2M$.
```

### Why nothing can escape

In the new coordinates the radial light rays satisfy

$$
dv\left[-\left(1-\frac{2M}{r}\right)dv+2dr\right]=0\,,
$$

which gives two families:

- ingoing rays: $v=const$,
- the second family: $\frac{dr}{dv}=\frac{1}{2}\left(1-\frac{2M}{r}\right)$.

For $r>2M$ the second family has $\frac{dr}{dv}>0$ and these rays move outwards. At $r=2M$ we have $\frac{dr}{dv}=0$ and the light ray stays at $r=2M$. For $r<2M$ we have $\frac{dr}{dv}<0$, so even the "outgoing" light rays move towards smaller $r$. Massive particles move inside the light cones, therefore they must also move towards $r=0$. The surface $r=2M$ is an **event horizon**, and the region inside it is called a **black hole**.

### The singularity at $r=0$

To decide whether a singularity is physical we need to look at scalars, because they do not depend on the choice of coordinates. In vacuum $R=0$ and $R_{\mu\nu}=0$, so the simplest useful choice is

$$
R_{\mu\nu\lambda\kappa}R^{\mu\nu\lambda\kappa}=\frac{48M^2}{r^6}\,.
$$

At $r=2M$ this is finite and equal to $\frac{3}{4M^4}$. For $r\to 0$ it diverges, and therefore $r=0$ is a true **curvature singularity** that cannot be removed by changing coordinates.

```{admonition} Exercise
:class: warning

Consider the probe with $E=1$ from the previous section. Show that the proper time it takes to fall from $r=2M$ to $r=0$ is $\Delta\tau=\frac{4M}{3}$. What is it in seconds for a black hole with the mass of the Sun?
```

```{admonition} Exercise
:class: warning

Check that $\frac{dr_\star}{dr}=\left(1-\frac{2M}{r}\right)^{-1}$ and derive the metric in the ingoing Eddington-Finkelstein coordinates.
```

```{admonition} Exercise
:class: warning

A fixed observer at $r_1=3M$ sends light with frequency $\nu_1$ to a fixed observer at infinity. What frequency is received?
```
