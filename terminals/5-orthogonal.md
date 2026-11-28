# 5. Checking Egan's Orthogonal

Formalise the physics of a universe with metric signature (+,+,+,+) from Egan's published notes and find
where the derivations need a hypothesis he did not state.

**From the catalogues:** `crawl/04` find 3; `crawl/24` item 28; neighbours: Dichronauts (`crawl/12` 57,
`crawl/14` 33), Incandescence (`crawl/12` 69, `crawl/14` 32), Scale (`crawl/12` 59), the relativistic hoop
(`crawl/03` 25).

**Primary source:** gregegan.net/ORTHOGONAL/ORTHOGONAL.html and its chapters (Riemannian electromagnetism,
thermodynamics, quantum mechanics); his Usenet posts under `gregegan@netspace.net.au` in sci.physics.research.

**On this machine:** nothing specific. Mathlib has the differential geometry and Lie theory to state field
equations; `~/dev/obend/lean/Obend/Geometry/` has discrete exterior calculus but no real numbers.

**First hard problem:** deciding what counts as the theory. Egan derives by analogy from Lorentzian physics
with signs changed; the formal object is "the same Lagrangian with a positive-definite metric", and each
chapter is then a theorem, a counterexample, or a place where the analogy needs an extra choice.
