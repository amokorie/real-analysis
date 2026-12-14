# Chapter 3 · Sequences and Series

A sequence is an ordered list $x_1, x_2, x_3, \ldots$ of real numbers, one for each natural number. Data arrive as sequences: yearly rates, daily temperatures, monthly prices. Analysis asks what happens to a sequence *in the long run*: does it settle down to a limit, swing back and forth, or grow without bound? This chapter gives the precise definition of a limit and builds the main tools for proving that limits exist, even when we cannot compute them: the limit theorems, the Monotone Convergence Theorem, the Bolzano–Weierstrass Theorem and the Cauchy Criterion. It ends with infinite series, which are limits of running totals.

**Sections**

- **Section 3.1, Sequences and Their Limits.** The $\varepsilon$–$K$ definition of a limit, uniqueness, tails, and first examples.
- **Section 3.2, Limit Theorems.** Bounded sequences, the algebra of limits, order and limits, the Squeeze Theorem and the ratio test.
- **Section 3.3, Monotone Sequences.** The Monotone Convergence Theorem, recursively defined sequences, square roots by iteration and the number $e$.
- **Section 3.4, Subsequences and the Bolzano–Weierstrass Theorem.** Subsequences, divergence criteria, the Monotone Subsequence Theorem, Bolzano–Weierstrass, and limit superior and inferior.
- **Section 3.5, The Cauchy Criterion.** Cauchy sequences, the Cauchy Convergence Criterion and contractive sequences.
- **Section 3.6, Properly Divergent Sequences.** Sequences that tend to $+\infty$ or $-\infty$, and comparison results.
- **Section 3.7, Introduction to Infinite Series.** Partial sums, geometric and telescoping series, the $n$-th term test, the harmonic and $p$-series, and comparison tests.

**Data thread.** Three public datasets carry the chapter:

- National infant mortality rates, 2007–2024, from CDC WONDER {cite}`cdc_wonder_lbd` (Sections 3.1–3.2);
- Daily and annual temperatures at Atlanta's airport from NOAA GHCN-Daily {cite}`menne_ghcnd_2012` (Sections 3.3–3.4);
- The monthly Consumer Price Index (CPIAUCSL), 1947–2026, from the U.S. Bureau of Labor Statistics via FRED {cite}`fred_cpiaucsl` (Sections 3.5–3.7).

A data series is always finite, so it never "converges" in the sense of this chapter. The data show what limits *model*: a level that a quantity settles near, a record that can only rise, a price index that grows without bound, a running total that may or may not level off.

## Chapter objectives

**You will understand**

- what it means for a sequence to converge, and why a finite list of values can suggest but never prove convergence;
- how completeness of $\R$ guarantees limits for monotone bounded sequences and Cauchy sequences, and convergent subsequences for bounded sequences;
- the difference between a sequence that diverges by oscillating and one that diverges to $\pm\infty$;
- that a series converges exactly when its sequence of partial sums converges, and that terms tending to $0$ is not enough.

**You will be able to**

- prove that a given number is the limit of a sequence using $\varepsilon$ and $K$;
- use the limit theorems, the Squeeze Theorem and the ratio test to find limits;
- prove convergence of recursively defined sequences by showing they are monotone and bounded;
- use subsequences to prove divergence, and find subsequential limits;
- decide whether a sequence is Cauchy or contractive, and bound the error of an iteration;
- test series for convergence with the $n$-th term, comparison, geometric and $p$-series tests;
- compute $\varepsilon$–$K$ tables, running records, subsequences and partial sums in Python on real data, and say what the data can and cannot show about a limit.
