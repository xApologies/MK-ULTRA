# Does an admitted Bandwidth action transfer the predicted continuity?

## 1. Decision

**A constructive yes for a specified observable and a conditional ER realization. The existing rules do not establish an actual native transfer for this state.** On the six-site traveling sector a single marked orientation advance can produce exactly the required two-site change in a relational quantity. It can be represented by the original R16 pair operation without adding a coefficient. In the native algebra, both the primitive advance and that particular interpretation as an ER transfer must be available on the actual History. Admissibility of a frame update in isolation is insufficient.

Three claims require different evidence.

- A typed step $F$ on the Unit-String changes the marked frame, connections and event history.
- A site observable $\mathcal C$ changes by the debit and credit of a directed ER transfer $X$. This is proved for a specified comparison below.
- The physical site content in (32.193) is that observable in the supplied context and the transported witnesses survive. This identification is still open.

The distinction matters even at an unchanged site. At update 2 site 2 has five units both before and after the round. The candidate transfer $X_{21}$ takes three of the five old units, with a separate $X_{32}$ bringing in three others.

## 2. A local commuting relation

Work with oriented addresses $j\bmod 6$ on one normalized configuration, with a fixed material comparison or a recoverable marked phase record. Write $m_j$ for its count of advances and $z_j=(j-m_j)\bmod 3$. The [assembly proof](../assembly/assembly.md) derives an exact rational rotation R from the field and the phase-pair function
$$
 C_j=\frac{B_{z_j,z_{j+1}}}{36},\qquad
 B=\begin{pmatrix}8&5&5\\5&8&8\\5&2&8\end{pmatrix}.
$$
Use the counts only on the comparison in which neighboring counts differ by at most one. For an eligible advance of j, $m_j$ is at most either neighboring count. Its residue decreases by one, with all other residues fixed. Substitution gives
$$
 C(F_jc) = C(c)+\delta_j(e_{j-1}-e_j),
 \qquad \delta_j=
 \begin{cases}1/12& z_j=0,1,\\0&z_j=2 .\end{cases}
$$
Here $e_j$ is the jth coordinate vector. Zero debit means a phase advance without positive material transfer. This calculation concerns the physical direction in which content moves to the preceding site. Reflect all site indices for the other direction.

For the **additional comparison** to the continuous White carrier, take the dimensionless fractions $C_j$ themselves as coordinates. R16.1–2, lines 90–160, gives the ordered operation $R^\delta_{u\to v}(a,b)=(a-\delta,b+\delta)$ with $0\le\delta\le\min(a,1-b)$. Thus
$$
 C\circ F_j=R^{\delta_j}_{j\to j-1}\circ C
$$
at each compatible prefix, with $\delta_j$ evaluated on the incoming state. Every stock stays between $2/36$ and $8/36$. Seat the six addresses on the closed ring so there is no external exchange. Each positive step has donor at least $5/36$ and recipient at most $5/36$ before the event. Both endpoints retain positive stock, pair sum is invariant, and the total stays one. On the first event at update 2, with site 2 acting first,
$$
 (5/36,5/36)\longmapsto(2/36,8/36).
$$
The required $1/12$ is strictly inside the R16 capacity interval $[0,5/36]$. Hence even requiring nonzero movement and midpoint preservation would not force the value. If site 3 acts first, $X_{21}$ instead takes $(8/36,5/36)$ to $(5/36,8/36)$. The previous study determined the amount from the wave, and independently by the directed turn constraint. Neither proof reads a physical coefficient from the capacity bound.

The White coordinate is a structural readout in R16, whose opening scope ends at T5. Its use here is a tested intertwining of maps. Extending that interpretation to a relational R2 exchange requires the original carrier and an authorized comparison. Normalizing the wave total does not turn it into Unit-String path length. The six named basin anchors are not a restriction to those exact values in the continuous R16 model. If a separate implementation required the literal grid of sevenths, this direct embedding would fail. R16 §§23–25 leaves the operative set $D_B$ inside the capacity interval and treats quantization as a separate readout.

## 3. Why the two-site observable is forced under a weaker premise

One can remove a prior assumption about the size of the neighborhood used by the observable. Suppose the synchronized stocks are those of the wave. Suppose every ordering of a round is comparable and the stock at a prefix depends on the resulting phase profile, with no dependence on the order after that profile is fixed. Keep the full ordered histories distinct. Suppose each mark can debit only itself and credit only its predecessor by a nonnegative amount. Require the earlier aggregate one-turn displacement in 18 rounds.

Take two different marks in adjacent positions of a schedule. Interchanging their order leaves the final phase profile after the two operations fixed. Hence the change in their respective debits has to give zero linear combination of $e_{i-1}-e_i$ and $e_{j-1}-e_j$. These two vectors are independent even when the marks are neighbors. Each debit is therefore unchanged. By adjacent interchanges every mark's debit within the round is independent of its position.

At synchronized boundaries the difference equation for these debits, in displayed units, is
$$
 x_{j+1}-x_j=(0,-3,3)_{j-n\bmod 3}.
$$
Its general solution is $x_j=(3,3,0)_{j-n\bmod 3}+\lambda_n$ with $\lambda_n\ge 0$. The total displacement is $18\cdot12+6\sum_n\lambda_n$, and one circuit requires $36\cdot6=216$. Thus every $\lambda_n=0$. The same conclusion follows if a channel known to be closed fixes the constant on each round. Each intermediate stock is then opening stock plus the incoming debit if that mark has advanced, minus its own debit if it has advanced. This recovers **all nine entries of B** without fitting a table or assuming dependence only on those two phases.

There is also a converse on overlapping rounds. On the graph of 423 profiles from the assembly proof, fixing the phase pair at $j,j+1$ fixes the adjacent integer heights there up to a common multiple of three. Fix a representative. All remaining heights obey the nearest-neighbor difference bound. They can be raised one local minimum at a time to the same maximal extension
$$
 U(v)=\min_{a\in\{j,j+1\}}\bigl(m_a+\operatorname{dist}_{\rm ring}(v,a)\bigr).
$$
Indeed if a site below U has a strictly lower neighbor, that neighbor is also below U by the unit difference bound for U. Descend until a weak minimum is reached. Raising it preserves the constraints. The sum of height deficits is finite and decreases by one. Neither fixed mark is ever used. Therefore all profiles with the same pair are connected, allowing reverse traversal of equalities, by moves leaving site j's stock unchanged. A single-valued phase-profile observable implementing the transfers must already factor through this pair. Each pair occurs in a synchronized round or an ordinary prefix, so the same table applies throughout. The checker verifies all 54 site-and-pair classes.

These arguments concern the projection onto the stock only. A History-dependent stock that distinguishes different words ending at the same phase profile need not satisfy this uniqueness theorem. The native equations do not require every permutation to be authorized.

## 4. Exact admission test on this branch

For each candidate at its actual prefix, the following tests are independent. They are a way to evaluate a source realization, not additional physical laws.

1. **Carrier and generator.** A normalized configuration, oriented address pair and marked phase transition must exist with an operative generator of the right type. R19 (28.5), (28.11–13), (28.39–42) and the original Unit String Graph §52 define availability using the actual generator family and intermediate compositions. The History extension must be available at that prefix. The connection or applicable selection rule must actually choose it for a prediction. A permitted possibility is a weaker claim.
2. **Geometry and material meaning.** Check the declared invariant, protected chirality and actual support, metric, incidence and boundary. QMO 66063–66104 allows a fixed restricted realization, including internal changes that preserve its conditions. It does not provide the physical dictionary. A scalar tied solely to invariant geometry stays constant. Relative phases on open links can be basis dependent. A retained, physically readable signed phase reference or equivalent History is required. If the earlier moving strengths are in the retained geometric tuple, a round of fixed-frame operations alone cannot implement their change.
3. **ER activation.** At each positive transfer r19 (32.183–185,194) requires $\mathrm{LinkAct}_{j,j-1}\ge\mathrm{LinkThresh}_{ER}$. On the fixed uniform comparison the wave forces $c_A^2 W=1/3$. If this W is exactly the effective weight with positive base $\bar w$, the test is $\theta_{ER}\le 1/(3c_A^2\bar w)\le 1$ at that event. On the changing example the positive transfers likewise use the higher bonds on the synchronized slice. Intermediate activation needs checking. Neither contrast-normalized Q in the saved data nor a nonzero weight determines the gate. The activity update (32.191–192) requires the actual propensities and reconnection input.
4. **Operation and delivery.** The required amount must belong to the actual permitted transfer set. The event algebra (32.193–196) requires a typed X on the ordered relation. The R2 identity conditions in Nature lines 643–651 and the applicable ancestry, recovery and persistence constraints must hold. If an R5 selection is used, the Atlas 128 ledger reads the redistribution path of an actual selected candidate. A minimum over unprovided candidates cannot be computed from the final stock. If the scalar configuration kernel is invoked, its actual admitted mass must be positive. It is distinct from the amount delivered.
5. **Composition.** For one event, check both destinations and the origin of the delivered content before re-resolution. For a loop, repeat at each reached continuation with updated controls. The observed 36 labels are one explicit matching, not elementary quanta.

**Why the implication cannot be unconditional.** In the same formal frame replay one may take site content to depend only on invariant geometry. With zero material flows this satisfies (32.193–194) and retains the same frame history. It does not reproduce the changing wave stocks as native content. Alternatively the projected observable above implements the target if supplied with the corresponding active, witnessed operations. If even the opening stocks must agree, a constant native allocation equal to those opening stocks still leaves a no-exchange continuation unless further constraints exclude it. R2 allows noninteraction. Pure Bandwidth restriction can also remove a positive generator or its later composition without altering the numerical capacity interval. These tests establish that the fixed-frame and conservation rules alone cannot select the material exchange. They do not exclude other native realizations.

[Exact tests](check_transfer.py) check incidence, all connected profile classes and the R16 bounds. [Original source ledger](../source/sources.csv) lists the studies and repository files used.
