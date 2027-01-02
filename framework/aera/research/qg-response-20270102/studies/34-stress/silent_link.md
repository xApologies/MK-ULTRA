# What the zero-gap link would have to remember

**Result.** In the six-channel phase projection, a zero-gap link is invisible to the current site force but visible to the metric. The two active slope responses determine exactly which response on the silent pair would balance the metric gains. For the signed D2 comparison the required change has a transverse component. Merely increasing or decreasing the response along the silent link's own direction cannot give a nonzero equal-gain metric with the specified orientation.

## 1. Two different observations at one cut

Use the conditional equal-length phase realization of [stress_transfer.md](stress_transfer.md), with the same screen and the same two unit stress inputs. At the **observation cut**, label the link just left of the signed center L, the link just right R and the equal-endpoint link O. Each has an opposite copy. Let $\ell,r,o$ be two-component **rows** containing the responses of the normalized weights of L, R, O to the two signed inputs. Use the mean of each opposite pair. Opposite differences drop out of the two displayed projections but can survive in other field components. The rows can refer to a causal impulse at a specified earlier cut. They are changes of weights, not the weights themselves.

Let $s=\ell+r$, $d=\ell-r$. The projection of the weight contribution to the force on the two site patterns, up to the alternating sign, and the direct two-component metric response, in units of $\sqrt2\lambda u^2$, are respectively
$$
F=\begin{pmatrix}-\sqrt3\,s\\d\end{pmatrix},
\qquad H=\begin{pmatrix}2o-s\\\sqrt3\,d\end{pmatrix}.
$$
For $F$ this follows from the field derivative. For $H$ the three unit link directions from the recorded phases are
$$
b_L=(-1/2,\sqrt3/2),\qquad b_R=(-1/2,-\sqrt3/2),\qquad b_O=(1,0).
$$
The two copies contribute $2(b_L^T\ell+b_R^T r+b_O^T o)$. These formulas hold at all 18 cuts. The common multiplication by $\lambda u^2$ is from the existing metric and weight units. Other metric derivatives, including motion of the covectors, require their own terms. No physical equality between $F$ and $H$ is presumed.

## 2. Invert the two gain tests

A real square response has equal nonzero gains exactly when its rows are orthogonal and of equal nonzero length. Denote the clockwise quarter-turn of a row by $J(a,b)=(b,-a)$.

- The **site force** requires $s\cdot d=0$ and $3|s|^2=|d|^2>0$. Equivalently $\ell$ and $r$ have equal length and meet at $120^\circ$.
- For the **metric** the difference $d$ must be nonzero. Orthogonality and equal length require $2o-s=\pm\sqrt3 Jd$. Consequently
$$
\boxed{o_{\rm required}=\tfrac12(\ell+r)\ \pm\ \tfrac{\sqrt3}{2}J(\ell-r).}
$$
The plus sign gives positive determinant, as required for an identity response times a nonzero scalar with consistently oriented screens. The other is a reflection. Neither gives a license to rotate or refit the physical detector. For a fixed target matrix $H_*$ in the declared units the stricter test is $\sqrt3 d=(H_*)_{2,:}$ and $o=[s+(H_*)_{1,:}]/2$. Failure of the second row cannot be repaired by the silent link.
- If equal gains in **both** observations are demanded at that cut, then $\sqrt3 Jd=\pm3s$, so $o=-s$ or $o=2s$. The common sign convention and transport must still be checked. For the additional case of unchanged total weight, $\ell+r+o=0$ selects $o=-s$. Conservation of continuity does not itself imply conservation of total bridge weight.

These are necessary geometric conditions under the tested identification. Equal gains of the intermediate site force are a diagnostic, not an extra law required by Einstein gravity.

## 3. What the moving D2 comparison actually gives

Take the signed D2 stress impulse one step earlier and undo the common input turn, as in [the transfer calculation](stress_transfer.md). Divide out the known common factor in the drift response. The observation-cut rows then are
$$
\ell=b_L,\quad r=x b_R,\quad o=x b_O,
\qquad 0<x<1 .
$$
The left product is strong–strong. The right and silent products each involve one weak amplitude. Direct substitution gives positive determinant and singular values $2+x,3x$ for $H$. The unique orientation-preserving equal-gain row with these two side rows held fixed is
$$
o_+=\left(\frac{1+x}{2},\frac{\sqrt3(1-x)}2\right),\qquad
\boxed{o_+-o=-(1-x)b_R.}
$$
The missing vector points exactly opposite to the right-link tensor direction at the observation cut. It vanishes in the uniform limit. The allowed algebraic reflection would use $o_-=(-(1+x),0)$ and reverses orientation. Thus a positive scalar amplification of the old silent response cannot suffice. The second metric row still has first component $-\sqrt3(1-x)/2$ in this transported convention. Matching an unrotated identity in these coordinates requires a change beyond the silent row alone.

This is a **residual to test**, not an equation to insert into activation. The required transverse component follows from the measured-geometry hypothesis, the moving strong and weak products and an equal-gain target. Nothing has been fitted. The site field, metric and vacuum must still be derived on the same branch. In particular a correction to this single-cut map would not alone resolve [the return obstruction](orbit.md).

## 4. Carry the signed comparisons through the actual discrete activation

Use [r19 (32.183–194)](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/framework/aera/r19/edition/chapters/0032-C17.md#L2520-L2602). For each directed occurrence before its gate, the candidate proposal is $q=a+(1-a)\Gamma^+-a\Gamma^-+\mathcal R$, the next activation $a'=\mathrm{clip}_{[0,1]}q$ and the actual product $w'=a'\bar w'$. The ordered pair must be bound to the symmetric metric entry separately.

For two admitted histories differing by the sign of one source contrast, denote half-sum by $E$ and half-difference by $O$. These letters denote comparisons, not energy or occupancy. The exact identity $O(XY)=E(X)O(Y)+O(X)E(Y)$ yields
$$
\begin{aligned}
O(q)={}&[1-E(\Gamma^+)-E(\Gamma^-)]O(a)\\
&+[1-E(a)]O(\Gamma^+)-E(a)O(\Gamma^-)+O(\mathcal R),\\
O(w')={}&E(\bar w')\,O(a')+E(a')\,O(\bar w').
\end{aligned}
$$
Calculate $O(a')$ after clipping the two proposals separately. With both strictly inside the interval it equals $O(q)$. At the common vacuum use the four signed matter preparations in [joint_test.md](joint_test.md) and repeat the odd comparison in the incident amplitude. For any product the doubly odd part consists of the even-even factor times the doubly odd factor in each order plus both products of complementary singly odd factors. Discarding the latter would silently drop matter–frame or activation–base cross terms. For discrete non-differentiable choices keep the finite contrasts and their admission records. A finite contrast alone need not be a linear susceptibility.

Carry the earliest changes along their inherited occurrences. The activation calculated at $n+1$ cannot alter the threshold already read at $n$. Evaluate both side rows as well as the quiet row, retain previous strengths and the identity and orientation of each share, and compare against §2. If only the quiet link is proposed to fix the D2 split, isolate the signed right-direction component in §3. A rule reading only the common scalar energy fails the signed experiment. A rule that reads the two endpoint orientations, the inherited right occurrence, or a base-weight change still needs its values evaluated. The argument list (32.192) supplies no such evaluation.

The archive provides unforced fields and branch labels. It does not include the four signed activation histories or a rule evaluating all of their propensities. The residual is therefore determined on the comparison, while the actual transfer remains open.
