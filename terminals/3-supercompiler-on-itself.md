# 3. Turchin's supercompiler applied to itself

A semantics-preserving supercompiler for a small language, then the three self-applications.

**From the catalogues:** `crawl/04` find 51; `crawl/03` find 13 (metasystem transition) and the Refal trail;
`crawl/22` item 7; `crawl/41`/`61` when they land (Refal, Pereslavl, Klimov, Romanenko, Abramov).

**On this machine:** `~/dev/obend/lean/Obend/Leaf/SelfApplicableMix.lean`, `SelfApplicableMixCore.lean`,
`Leaf/Specialize.lean` (partial evaluation with a self-applicable mix); `~/dev/svenvs` (a compiler that
replaces its own passes behind a frozen checker; fetch `origin/main`, the local checkout is stale).

**First hard problem:** the whistle and generalisation. A supercompiler terminates by deciding when a
configuration is "the same again" and folding; self-application makes the supercompiler's own driving loop
the program being driven, and the generalisation that is safe for user programs usually destroys the
specialisation one wanted. This is where the Moscow and Pereslavl attempts stalled, by the catalogues' account.

**What to pick first:** the object language. Refal itself, a first-order functional core, or the language the
supercompiler is written in from day one.

**Added from `crawl/41-claude-soviet.md`:** find 8, Ershov's mixed computation in Novosibirsk, with Bulyonkov's
memoir (computer-museum.ru/books/n_ershov/2_ershov_sv.htm): a generated analyser beat the handwritten one,
which never had all its errors rooted out. Find 16 is Turchin; refal.botik.ru and his "Cybernetic Foundation
of Mathematics" are listed as unmined.
