# 2. Typed AlChemy, and normalisation as a performance problem

A flask of well-typed terms where collision is application and the product is a normal form; and, next to it,
a fast evaluator for cubical terms.

**From the catalogues:** `crawl/04` finds 28 (typed AlChemy), 27 (the soup), 38 (homotopy groups by running the
proof); `crawl/03` finds 52 and 69 (Fontana's reactor, Futamura by collision); `crawl/12` find 32 (chemlambda);
`crawl/11` find 65 (non-deterministic interaction nets); `crawl/42` and `crawl/62` when they land.

**On this machine:** `~/dev/obend/lean/Obend/Hardware/Hvm/{Inet,Net,Model,Lower}.lean`,
`HvmStrongConfluence.lean` (strong confluence proved), `hardware/hvm/*.hvm`, the `obend-emit-hvm` executable;
`Core/Cubical2LTT.lean`; `~/dev/stella` (stellar resolution engine, Rust, stalled May).

**First hard problem (flask):** which typed calculus. Fontana and Buss pointed at a typed level and did not
build it. Simple types make most collisions inert; dependent types make "does this application type-check" an
expensive reaction condition. The choice decides whether anything self-maintaining appears.

**First hard problem (normaliser):** Brunerie's number is a closed cubical term whose normal form is ±2; it
resisted evaluation for years. Treating the evaluator as a database engine (sharing, memoised compositions,
parallel reduction) is the untried approach.
