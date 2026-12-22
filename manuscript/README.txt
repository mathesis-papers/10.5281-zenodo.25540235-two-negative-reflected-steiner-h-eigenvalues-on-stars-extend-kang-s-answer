Two negative reflected Steiner H-eigenvalues on stars extend Kang's answer to Cooper and Du
Haobo Ma and Wenlin Zhang, 20 December 2026. CC BY 4.0.

Build with tectonic note.tex (Tectonic 0.17.0), or run pdflatex note.tex twice.
The bibliography is included. Run python3 verify.py with Python 3.9 or later.

The written proof covers the two parameter ranges in Theorem 1 and the
quartic obstruction for vectors constant on the leaves. The linked Lean
declarations star_negative and result give existence for n=48 at all even
orders k >= 4 and failure of universal positivity.

The finite checks use fractions. Direct rows at t=1/4,1/2 cover (n,k) =
(3,4),(5,6),(24,4),(25,4),(48,4). The two endpoints for Kang's polynomial
use n=30. Sign checks cover 3 <= n <= 60 and even 4 <= k <= 26 in each
applicable theorem range, plus t=1/2 for n=48. Four evaluations identify
the cubic in Proposition 2. Two 48-step bisections bracket quartic roots
for n=25.
