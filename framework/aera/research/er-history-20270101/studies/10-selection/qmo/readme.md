# Independent run of the repository evaluator

[replay.py](replay.py) imports the unchanged, digest-checked configuration_lift.py, native_configuration_correspondence.py and corridor_geometry.py from api/gr-qmo/mk43_integration. The [source ledger](../source/sources.csv) identifies the exact revision. The original evaluator checks the supplied frame sector and preserves a History of marked primitive paths. It receives neither the itinerary of the 36 shares nor any ER transfer amount. See the [receipt](receipt.txt), [trace](trace.csv) and [independent trace check](check_trace.py).

The geometry is a closed great circle with six marks. Its round length is divided by the circumference, so the normalized length is one. The fixed comparison preserves the oriented base and uses the synchronized flat connection. Given wave samples $(a,b)$ in current, previous order, use $X=(a,-b,b-a)$ and cyclic permutation $P(x,y,z)=(z,x,y)$. With $\Pi$ the orthogonal projection onto the direction $(1,1,1)$, the proper rational rotation $R=2\Pi-P$ sends $X(a,b)$ to $X(a-b,a)$ and has order six. Its square performs the synchronized neighboring shift. At site $j$ use $R^{2j+m_j}$ where $m_j$ counts advances. The signed phase label $z_j=(j-m_j)\bmod3$ is recovered as minus that exponent modulo three. The stock comparison in [the selector proof](../generator/selector.md) uses both phase labels. No current is passed to the original functions.

Test both uniform and alternating sign patterns and their reversals with sign-preserving primitive blocks. There is one supplied successor per primitive frame. Its normalized weight is necessarily one. The adapter chooses the next mark, taking the two first senders before both relays and leaving the two silent marks last. Within each role ascending address gives the printed order. This is a diagnostic choice. The original function does not choose a schedule, activation or material exchange law. Neither the choice of sign, nor the restricted support, nor the transfer interpretation is authenticated by the run.

For each sign pattern the computed phase reading gives 72 positive and 36 silent steps. All 108 enter with the identical ordered amounts eight and five. The code tests the primitive path and sign on each step. Final nodes and incident connections return, with the full 108-event word appended. The original evaluator leaves native verification false. The true conditional geometry field applies to the supplied frame construction only. Primitive.identity names a primitive state in this implementation. The replay records a site, primitive path, frame word and protocol. None of those fields in this input binds one of the three transported occurrences at re-resolution.

Rerun the original evaluator with an existing checkout or the three modules in the original relative directory. From the extracted package use

~~~sh
python3 -I -B qmo/replay.py /path/to/MK-ULTRA
~~~

The adapter checks the module hashes before import and compares every output row to the archive. The path is a local directory. The test does not fetch files or write to the checkout.
