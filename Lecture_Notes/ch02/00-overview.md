# Chapter 2 · The Real Numbers

Calculus uses the real numbers without asking what they are. Analysis asks. This chapter lists the properties of $\R$ that every later proof relies on. There are three groups: the **algebraic** properties (the rules of arithmetic), the **order** properties (the rules for inequalities), and the **completeness** property, which says $\R$ has no gaps. The first two groups are shared with $\Q$. Completeness is what separates $\R$ from $\Q$, and it is the property that makes limits, continuity, and the rest of the course possible.

**Sections**

- **Section 2.1, The Algebraic and Order Properties of $\R$.** Field and order axioms, $\sqrt 2 \notin \Q$, working with inequalities, and the arithmetic–geometric mean and Bernoulli inequalities.
- **Section 2.2, Absolute Value and the Real Line.** Distance, the Triangle Inequality, and $\varepsilon$-neighborhoods.
- **Section 2.3, The Completeness Property of $\R$.** Upper and lower bounds, supremum and infimum, and the Completeness Property.
- **Section 2.4, Applications of the Supremum Property.** Suprema of functions, the Archimedean Property, existence of $\sqrt 2$, and the density of $\Q$ in $\R$.
- **Section 2.5, Intervals.** Types of intervals, the Nested Intervals Property, decimal expansions, and the uncountability of $\R$.

**Data thread.** Daily temperatures at Atlanta's Hartsfield–Jackson airport from NOAA's Global Historical Climatology Network–Daily {cite}`menne_ghcnd_2012`. A finite record of temperatures always has a largest value, but whether a *supremum* is attained, which upper bounds are "best," and how far an observation can be from a forecast are questions about $\R$, not about the data. This chapter makes them precise.

## Chapter objectives

**You will understand**

- which properties of $\R$ are axioms and which are theorems, and why completeness is the one $\Q$ lacks;
- the difference between the maximum of a set and its supremum;
- why measured data are rational numbers on a grid, while the quantities they measure live in the continuum $\R$.

**You will be able to**

- prove inequalities from the order axioms, and solve inequalities as sets;
- use the Triangle Inequality and its reverse form to bound errors;
- prove that a number is the supremum or infimum of a set using the $\varepsilon$-characterization;
- apply the Archimedean Property and the density of $\Q$;
- use nested intervals and bisection, and explain why $\R$ is uncountable;
- compute empirical bounds, residuals, and bisection thresholds in Python on NOAA data, and document missing values.
