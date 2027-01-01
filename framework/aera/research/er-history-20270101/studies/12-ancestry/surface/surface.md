# How earlier History can reach R1

## What is being tested

This result applies to the archived H2 reconstruction and its E043 and E050 extensions. ER33 runner lines 12–28 identify its status. It is one reconstructed implementation, with no demonstrated identification of its hydrogen cells and the native six-site Helicon. It contains a real route from inherited environment to the later R1 surface. The same implementation gives an exact obstruction to a directed transfer between its two identically prepared components.

## The actual surface and its symmetries

At a cell, let $B(P)$ be the mean absolute persistence difference from existing grid neighbors. Let $N$ subtract the array minimum and divide by its range, returning the zero field if the range is below $10^{-12}$. Let $[x]$ clip to $[10^{-12},1]$. With shell arrays $u,v$ and fixed environment-admissibility input $E$, the R1 code of the runner, lines 75–91, 132–146 and 387–400, gives in real arithmetic

$$
 d=N(N(B(P_A))+N(B(P_B))),\qquad
 h=\left(\sqrt{[u][v]}\,[E]\,(0.05+0.95d)\right)^{1/3},\qquad s=N(h).
$$

The exposure floor inside the source geometric mean applies to each input, not to the product. The calculation is symmetric under exchange of the two manifolds. For $P\mapsto aP+b$ with $a\ne0$, $B$ scales by $|a|$. The normalized geometry survives whenever both ranges stay above the cutoff or both are discarded. Reflection $P\mapsto1-P$ preserves even the unnormalized boundary. Distinct shell allocations with the same clipped pointwise product yield the same $s$. For nondiscarded $h,h'$ the two surfaces agree exactly when $h'=ah+b$ with $a>0$, by solving the normalization formula. Outside the discarded case, positive support means that a cell exceeds the global minimum of $h$. An absolute geometric threshold does not follow.

The alignment of the two chirality fields is calculated separately. It enters the later R4 overconstraint and R5 decision at lines 447 and 463–466. It does not multiply this R1 surface. At fixed prepared data a flip of one chirality array can therefore change R5 without changing $s$ or R2 exchange. In contrast, initial chirality can affect preparation through the ER tensor sign index, absolute chirality, and adjacency updates. Initial geometry can enter through parity of cell addresses and the six-neighbor stencil. No signed marked Helicon phase or its ordered event word is read explicitly. The code supplies no identification of $s$ with ER LinkAct, or of a positive $s$ with native admission.

## Where memory enters

The baseline creates a fresh environment. E043 takes an optional stored environment while initializing fresh twin states. Write $X,M,L,V$ for its chirality, adjacency, corridor and persistent memory fields. Superscripts below denote T-stage outputs. Use $C^0$ and $\chi$ for the common input inventory and source chirality. The path through the code is particularly short.

1. T1 reads $M^1=0.94M+0.06N(|0.94X+0.06\chi\,2C^0/(1+2C^0)|)$. The conductivity used downstream is the clipped field $E(1+0.10M^i)$ at the applicable stage.
2. T2 updates $C$ using $M^1$, then forms $G=N(B(C_A^2+C_B^2))$ where the superscript 2 is the stage. It sets $M^2=0.90M^1+0.10G$. T3 updates continuity using $M^2$, sets $L^3=0.89L+0.11\,\mathrm{proto}$ and forms $M^3=0.86M^2+0.14N(G+L^3)$. The prototype is independent of the inherited environment.
3. Write $D_i=N(\sum B(P^i))$ for the boundary readout used at T5. At T4 the code uses $D_4=N(B(\sum P^4))$, equal here for twins. These persistence fields are independent of inherited memory. T4 gives $M^4=0.86M^3+0.14D_4$. T5 gives $M^5=0.78M^4+0.22N(L^3+D_5)$. T5 and T6 redistribute both shells and continuity through conductivities reading $M^4$ and $M^5$, respectively. The later T6 environment write occurs after those redistributions. T7 renormalizes continuity and leaves shells and persistence fixed.
4. Thus, with fixed source fields, equality of $M^1$ together with a spatially constant difference in $L$ suffices for identical prepared continuity, shells, R1 surface and R2 amounts. The constant vanishes inside both normalizations. The initial $V$ never enters those fields. This is a sufficient condition, not an inverse for the past.

If only $V$ and a constant offset of $L$ differ, with $X,M$ identical, even subsequent common re-entries preserve this blindness in exact arithmetic. T6 introduces the corridor offset only inside a normalization for its adjacency write. R4 normalizes the sum of adjacency and corridor memory. The same candidate leads to the same branch, which multiplies the inherited offset by a spatially constant factor. Remaining persistence differences do not feed back. This induction concerns the surfaces and exchanges. The memory fields themselves and their means need not agree.

## Projective persistence is insufficient for re-entry

E047 isolates the R7 scaling $E_{\rm env}\mapsto0.90E_{\rm env}$. It preserves a positive ray. That is a different operation from a fresh E043 traversal. Here is an exact counterexample on a four-cell open strip with the original T coefficients. Take unit occupancy, chirality, ER gains and the remaining fixed channel inputs, except for a one-cell shell $(1,0,0,0)$. Use the ordinary two-component branch with pair closure enabled. Only the inherited adjacency memory is nonzero, $(t,0,0,0)$, for $t=1$ or $0.90$. The two inputs are on the same ray.

Uniform occupancy remains uniform by zero gradients. Persistence stays spatially uniform. At T3 the normalized prototype equals the shell pulse since all three other entries coincide at the lower value. Thus both the T3 and T5 normalized corridor terms equal that pulse. The first T5 conductivity reads adjacency $z=0.86[(0.94)(0.90)(0.86)t+0.14]$ at the first cell and zero elsewhere. At T6 it reads $v=0.78z+0.22$ there. Put $a=(0.30/6)(1+z/20)$, $h_6=0.32/6$, $b=h_6(1+v/20)$. The factor $1/20$ comes from averaging two endpoint conductivities with the original $0.10$ multiplier. Successive conservative updates give the identical final shell on each side

$$
 (1-a-b+2ab,\ a+b-2ab-ah_6,\ ah_6,\ 0).
$$

As $t$ rises between the two inputs, the first entry decreases, both interior entries increase, and the last is the fixed minimum. This follows by substitution in the two cases with exact fractions. The surface's unnormalized field is the cube root of $0.05$ times each clipped shell value. The minimum is unchanged and the maximum decreases. Therefore both normalized interior readings increase strictly. Even the R2 gross amount changes. This example isolates the surface calculation, independent of later pair survival. Constant closure would not give a meaningful correlation diagnostic.

## Why this still cannot choose the proposed net transfer

The baseline and E043 both start with two copies of the same fields, distinguished by a label only. The same operations act on each copy with shared inputs. Induction therefore preserves equality through T7 for every common inherited environment. At R2 let $q=(3/25)s$ from the archived exposure. The signed amount at a cell is $q(C_A-C_B)=0$. Both gross amounts can vary with History, but they are equal. The R2 operation preserves this equality, while R3–R7 never modify the pair's inventories or shell fields. E050 adds only an R4 stress. Therefore the signed exchange in these twin runs is zero through every cycle. A new interpretation in which distinct site amounts enter R2 separately would require its own map. The twin result is not a no-go for every ER realization.

## Source controls and reproduction

The [offline test](check_surface.py) checks the rational controls. The [source replay](replay_surface.py) pins all four inputs by digest and loads only the reviewed function definitions. It checks both extension bodies against the runner and executes small six-cell open-strip tests using binary masks, sign fields and the original coefficients. There is also a four-cell replay of the exact shell calculation above. Neither strip represents the periodic Helicon. Values in the [receipt](receipt.txt) measure these diagnostic inputs only. The E050 test suppresses its first R4 candidate, then passes the returned environment to a fresh E043 preparation. Only that re-entry shows the changed R1 surface. The coupling between these calls is a comparison, not an inferred automatic feedback schedule.

~~~sh
python3 -I -B surface/check_surface.py
python3 -I -B surface/replay_surface.py /path/to/MK-ULTRA
~~~

The second command uses NumPy. Source locations at b64366b63976aba49dfb657ad3d87b3bd4ddfe14 are listed at the top of the replay script. ER33 runner lines 109–146, 163–225, 259–364 and 370–533 specify the stencil, tensor, preparation and interaction. The T-stage numbers come from phase3_ready_pipeline.json. E043 lines 14–16 and 71–179 specify inherited intake and preparation. E050 lines 18–69 preserve R1 and R2 and add downstream stress. E047 R7_PROJECTIVE_HISTORY_PERSISTENCE_THEOREM.md §§1–3 specifies the isolated scaling.
