# Chapter 5 · Continuous Functions

A function is continuous at $c$ when its limit at $c$ exists and equals its value there: small changes in the input cause small changes in the output. Continuity is the property behind most of what we expect from a "well-behaved" model. On a closed bounded interval, a continuous function is bounded, attains a maximum and a minimum, and takes every value between any two of its values. This chapter proves those facts, strengthens continuity to *uniform* continuity, gives an alternative approach through gauges, and studies monotone functions and inverses.

**Sections**

- **Section 5.1, Continuous Functions.** Continuity at a point and on a set, the sequential criterion, and examples of discontinuity, including Dirichlet's and Thomae's functions.
- **Section 5.2, Combinations of Continuous Functions.** Sums, products, quotients, absolute values, square roots, and compositions.
- **Section 5.3, Continuous Functions on Intervals.** The Boundedness Theorem, the Maximum–Minimum Theorem, the Location of Roots Theorem (bisection), and Bolzano's Intermediate Value Theorem.
- **Section 5.4, Uniform Continuity.** Uniform continuity, the Uniform Continuity Theorem, Lipschitz functions, and approximation by step and piecewise-linear functions.
- **Section 5.5, Continuity and Gauges.** Gauges, $\delta$-fine partitions, and new proofs of the main theorems of Section 5.3.
- **Section 5.6, Monotone and Inverse Functions.** One-sided limits and jumps of monotone functions, and the Continuous Inverse Theorem.

**Data thread.** Daily temperature and precipitation at Atlanta's airport from NOAA GHCN-Daily {cite}`menne_ghcnd_2012`, and the monthly CPI from FRED {cite}`fred_cpiaucsl`. Two kinds of continuous functions are built from the data: a smooth seasonal model fitted by least squares, and the piecewise-linear curve that joins consecutive observations. The theorems of this chapter apply to these functions, not to the raw tables, and the examples show what each theorem does and does not say about the underlying data.

## Chapter objectives

**You will understand**

- continuity as "limit equals value," and the role of the domain in deciding where a function is continuous;
- why closed bounded intervals matter: the Maximum–Minimum and Intermediate Value Theorems can fail on open or unbounded intervals, or for discontinuous functions;
- the difference between continuity and uniform continuity, and why they agree on closed bounded intervals;
- why monotone functions can only have jump discontinuities, and when inverse functions are continuous.

**You will be able to**

- prove continuity or discontinuity at a point with $\varepsilon$–$\delta$ or sequences;
- use combinations and compositions to establish continuity of models;
- apply the Maximum–Minimum and Intermediate Value Theorems, and locate roots by bisection with a guaranteed error;
- prove or disprove uniform continuity, and compute Lipschitz constants of piecewise-linear interpolants;
- construct $\delta$-fine partitions for a gauge;
- compute inverses of monotone functions in Python, such as the day by which half a year's rain had fallen.
