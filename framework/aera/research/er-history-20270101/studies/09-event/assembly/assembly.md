# How one marked orientation change can redistribute a two-site observable

**Result.** The restricted Bandwidth formula can reproduce the previous transfer as a change in a specific relational observable. Its required inputs are a marked material phase at a site and at its next neighbor, or equivalent retained History data. A test on just three neighboring phases determines exactly when one advance has the required incoming and outgoing amounts. The result applies beyond synchronized rounds. It does not equate frame re-expression with an authorized ER transfer.

## 1. The distinction between primitive states and spatial sites

R19 chapter 32 lines 5026–5057 and canonical GR QMO lines 65804–65833, 66063–66089 give the accepted assembly on its restricted domain. An event between primitive states at a mark j changes that orientation, transforms its incident connections, and appends the event and context. It leaves the other site states, protected data and base geometry fixed. The two primitive state indices of $F$ do not label the two addresses of $X_{j,j-1}$ in r19 lines 2594–2620. The mark must be supplied, including any schedule or eligible choice.

If each site amount depends only on that site's own primitive state and unchanged geometry, the unmarked recipient's amount is unchanged. Therefore **no isolated marked action can implement a positive two-site debit and credit under that interpretation**. This applies even to the broader one-site replacement in QMO 65946–65954 when the recipient's arguments remain unchanged. A function of a pair of adjacent phases evades the locality obstruction. In the class of site observables depending on a fixed stencil of primitive orientations, the minimal stencil for site j must include j for its debit and $j+1$ for its credit. A solely geometric invariant or a physical quotient identifying the re-expression with the same state still excludes this construction, as in QMO 65944.

## 2. The wave gives an exact rational rotation

Use the previous pure wave in the direction in which the pattern advances by one site and the content travels to the preceding site. Let a and b be successive local field samples, current then previous. The temporal map is $(a,b)\mapsto(a-b,a)$ and the neighbor map on synchronized samples is $(a,b)\mapsto(-b,a-b)$. Put
$$
 X(a,b)=(a,-b,b-a)^T,\quad P(x,y,z)^T=(z,x,y)^T,\quad
 \Pi=\mathbf 1\mathbf 1^T/3,\qquad R=2\Pi-P .
$$
On the zero-sum plane, $R=-P$ and $RX(a,b)=X(a-b,a)$. On its normal, R is the identity. Thus R is the orientation-preserving extension of the measured plane motion to this triple space, belongs to $SO(3,\mathbb Q)$, has order six and satisfies $R^2X(a,b)=X(-b,a-b)$. No angular speed or axis was fitted. This meets the exact matrix type at QMO 65833. The triple is computed from local samples at their own stage. An intermediate state need not be a simultaneous field snapshot.

For a comparison to the synchronized flat frame branch, take $\rho_j=R^{2j+m_j}$ relative to the common start and $G_{j,j+1}=\rho_{j+1}\rho_j^{-1}$. Here $m_j$ counts recognized forward advances at j in the retained word. An advance applies $h_j=R$ with all other h equal to identity. Then $G'_{uv}=h_vG_{uv}h_u^{-1}$ exactly. The trace of $G_{j,j+1}=R^{2+d_j}$ for $d_j=m_{j+1}-m_j=-1,0,1$ is respectively $2,0,-1$. Trace on an **open** edge is frame dependent under independent changes of basis. This comparison requires a shared material reference, or a separate phase record whose use is justified under the actual equivalences.

## 3. Recover the unique local stock on the tested domain

Write $\xi=\exp(2\pi i/3)$ and $Y_j=Y_0^0\xi^{j-m_j}$ for the squared marked wave phase, with $|Y_0^0|=1$. For the saved branch $Y_0^0=1$. The scalar Y is equivalently the square of the normalized complex coordinate $a+i(a-2b)/\sqrt3$ of the two local samples. The three phase residues of the saved orbit can also be initialized by the chronological storage pairs $(8,5),(5,8),(5,5)$ respectively in the saved units, then decremented on each recognized advance. This latter implementation needs only the initial observable and a History that distinguishes the signed advance at the correct address.

Let $C$ and $S$ denote the stock and amount sent as fractions of the total. We use the previous symmetric wave allocation and backward-only transfer. On a synchronized layer it gives
$$
 18 C_j=3+\Re(\xi^{-1}Y_j),\qquad 18S_j=1-\Re(\xi Y_j).
$$
For a single partially executed round, each $d_j$ is one of $-1,0,1$. It can be inferred locally as the **unique representative in that set** satisfying $Y_{j+1}/Y_j=\xi^{1-d_j}$. If the incoming neighbor has advanced early, add its scheduled transfer to the synchronized value. If the site itself has advanced first, subtract the neighbor's still missing transfer from the new synchronized stock. This forces
$$
 18C_j(Y_j,Y_{j+1})=
 \begin{cases}
 2-\Re(\xi Y_j)&d_j=-1,\\
 3+\Re(\xi^{-1}Y_j)&d_j=0,\\
 4&d_j=1.
 \end{cases}
$$
Indeed for $d_j=1$ the added amount in these units is $1-\Re(\xi^{-1}Y_j)$. For $d_j=-1$ the missing amount is $1-\Re(Y_j)$, and $1+\xi+\xi^{-1}=0$. All three pair types occur in ordinary rounds if every mark order is allowed. Thus any observable on those phase pairs that agrees with the synchronized stocks and individual transfers must have these values. This uniqueness holds only on the tested domain, under the specified interpretation.

With $z_j=j-m_j\bmod3$, the saved branch gives this small table. Row and column label the phases at j and $j+1$ respectively. Values are in units of $1/36$ of the total.

| $z_j$ | 0 | 1 | 2 | Sends on an advance |
|---|---:|---:|---:|---:|
| 0 | 8 | 5 | 5 | 3 |
| 1 | 5 | 8 | 8 | 3 |
| 2 | 5 | 2 | 8 | 0 |

**At update 2, before any mark advances**, sites 1, 2 and 3 have residues $2,0,1$. Advancing site 2 changes its residue to 2. Its stock goes from 5 to 2, and site 1 goes from 5 to 8. Every other entry is unchanged. Later the incoming transfer from 3 restores site 2 to 5. This order is a test of the phase observable, not a claim about a scalar-gradient schedule. If site 3 goes first, site 2 instead goes from 8 to 5 at its own event. The amount sent remains 3.

## 4. Exact local condition for a transfer, including overlapping rounds

Always decode d from the phase pair into $-1,0,1$. At j's advance $Y_j$ changes to $\xi^{-1}Y_j$. The two affected differences are $d_j\mapsto d_j-1$ and $d_{j-1}\mapsto d_{j-1}+1$, with results represented in the same three-value set. Direct substitution gives
$$
 C'_j-C_j=-S_j+\tfrac16\mathbf1_{d_j=-1},\qquad
 C'_{j-1}-C_{j-1}=S_j-\tfrac16\mathbf1_{d_{j-1}=1}.
$$
Thus **both** changes are correct exactly when
$$
 \boxed{d_{j-1}\le0\le d_j.}
$$
From equal counts, these inequalities say the mark is a weak local minimum of the advance counts. By induction all neighboring count differences remain within one, so the decoded differences agree with the actual ones. The stock stays strictly positive and sums to one. If both inequalities fail the total is still conserved, yet the signed transfer is wrong. This is why a global balance test can pass a false event.

In this mathematical comparison there is always an eligible site, since a global minimum suffices. All infinite sequences obeying this test advance every site without bound. Indeed the ring diameter bounds the difference between any two counts by three, while their sum increases by one at every step. This is a kinematic statement. Neither indefinite nonlinear stability nor availability under additional native restrictions follows.

The reachable phase profiles are exactly those whose decoded differences sum to zero. Necessity follows by telescoping. Conversely integrate such differences to integer heights, choosing the common offset to match the first phase and make all heights nonnegative. Build the target one level at a time. To reach level k at a site, both neighbors must already have reached at least $k-1$ since their target heights differ by at most one. Thus each increment satisfies the local condition. Any resulting profile can in turn be leveled by raising minimum sites and then advanced to the initial phase. There are 141 choices of six differences with zero sum and three starting residues, hence 423 profiles. These are states of this observable, not full History-bearing Unit Strings.

## 5. Preserve the earlier labels without exchanging them for equivalent endpoints

Let $L_j^n$ and $M_j^n$ denote the earlier labeled stock and its departing subset at synchronized step n. At local count n, use $L_j^n$ if $d_j=0$. For $d_j=1$ include the early arrivals $M_{j+1}^n$. For $d_j=-1$ exclude $M_{j+1}^{n-1}$, which have yet to arrive. A permitted sender has $d_j\ge0$, so every original departing label is present. Send exactly $M_j^n$ to $j-1$. The recipient has already completed at least n advances and at most $n+1$, so the transfer is an early arrival or supplies the missing arrivals. The synchronized recurrence for the sets proves this rule by induction. In particular no incoming label moves a second time at the same layer. The signed phase change from a move is two sixths minus any advance already made by the recipient in that layer, followed by its pending negative sixth if still due. Thus a completed move contributes one positive sixth, a wait one negative sixth, as in the original record. A label with six moves and twelve waits closes one phase turn backward over 18 completed layers.

The [executable check](check_assembly.py) verifies the rational matrices, all arbitrary-phase identities, and 2,538 choices on the 423 profiles. Of these, 1,260 meet the two-site test, 342 fail it even with total stock conserved, and 936 fail total conservation. It also tests the saved 36 labels over all 7,560 eligible choices including the six possible layer offsets modulo 18 for each phase profile. These tests reuse [the original site record](../source/joint_history.csv) and [the original label record](../source/strand_history.csv). The label test uses the earlier periodic matching. Distinct retained event words have not been identified.

## 6. Native scope

To realize this calculation as a physical X, the primitive block must contain the relevant states, the marked steps must be allowed with the actual positive admitted weights if the scalar kernel is used, and their intermediate compositions and identity witnesses must pass. The ER link and ordered event must satisfy r19 (32.183–196). The carrier must identify the phase-pair observable with transferable continuity and preserve it under the actual representation changes. A history-based computation is invariant under changes preserving its seed and recognized signed events. A physical equivalence erasing those data need not preserve it. No probability, acceptance threshold or new event has been inserted.

Sources for these limits include r19 chapter 28 lines 134–186 on admissible composition, chapter 30 lines 76–106 and 285–310 on identity transport, and chapter 32 lines 5430–5457 on the Helicon descriptor. QMO 65581–65618 and 65873–65934 distinguish a typed generator, its weight and a composite. QMO 66063–66089 adopts the restricted frame action. QMO 66095–66141 separately allows some internal occupancy changes in broader shell and corridor families but requires their actual domains and the ER-to-Unit-String correspondence. Neither the shell allowance nor the algebraic frame test establishes that the transfer is admitted on this particular configuration.
