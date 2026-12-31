# Conventions

This page collects the conventions used throughout these notes. Different textbooks make different choices, so check these first when comparing formulae.

## Metric and indices

- The metric has signature $(-,+,+,+)$, so that $\eta_{\mu\nu}=\textnormal{diag}(-1,1,1,1)$. Timelike intervals have $ds^2<0$ and $c^2d\tau^2=-ds^2$.
- Greek indices $\mu,\nu,\ldots$ run over all spacetime coordinates $0,1,2,3$. Latin indices $i,j,\ldots$ run over spatial coordinates only.
- Repeated indices, one up and one down, are summed over.
- Symmetrisation and antisymmetrisation include the normalisation factor:

$$
T_{(\mu\nu)}=\frac{1}{2}(T_{\mu\nu}+T_{\nu\mu})\,,\qquad\qquad T_{[\mu\nu]}=\frac{1}{2}(T_{\mu\nu}-T_{\nu\mu})\,.
$$

## Curvature

$$
\begin{align*}
&\nabla_\mu v^\nu=\partial_\mu v^\nu+\Gamma_{\mu\,\,\,\lambda}^{\,\,\,\nu}v^\lambda\,,\\
&[\nabla_\mu,\nabla_\nu] v^\lambda=R_{\mu\nu\,\,\,\kappa}^{\,\,\,\,\,\,\lambda} v^\kappa\,,\\
&R_{\mu\nu}=R_{\lambda\mu\,\,\,\nu}^{\,\,\,\,\,\,\lambda}\,,\qquad R=g^{\mu\nu}R_{\mu\nu}\,,\\
&G_{\mu\nu}=R_{\mu\nu}-\frac{1}{2}g_{\mu\nu}R=8\pi G\,T_{\mu\nu}\,.
\end{align*}
$$

With these choices the two-sphere has positive Ricci scalar. Note the position of the indices on the Riemann tensor: the pair of derivatives comes first. Many books write the same object as $R^{\lambda}_{\,\,\,\kappa\mu\nu}$.

## Units

- **Weeks 1-2:** factors of $c$ are mostly written explicitly. We state it when we set $c=1$.
- **Weeks 3-6 and 9-10:** $c=1$.
- **Weeks 7-8:** $c=G=1$, so mass has units of length. To restore SI units replace $M\to\frac{GM}{c^2}$ and $t\to ct$.
- **Week 11:** $c=1$, but $G$ is written explicitly.

## Notation

- $\stackrel{\star}{=}$ means "true in local inertial coordinates at the point $p$" (or, in Week 11, "true in the rest frame").
- A dot denotes a derivative with respect to the parameter along a path, $\dot{x}^\mu=\frac{dx^\mu}{d\lambda}$. The exceptions are Newtonian equations and the Friedmann equations in Week 11, where it denotes $\frac{d}{dt}$.
- The symbol $\phi$ is used for a scalar field, the Newtonian potential, rapidity (Week 2) and the azimuthal angle. The meaning should be clear from the context.
