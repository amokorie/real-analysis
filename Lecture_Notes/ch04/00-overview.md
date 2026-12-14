# Chapter 4 · Limits

Chapter 3 asked what happens to $x_n$ as $n$ grows. This chapter asks what happens to $f(x)$ as $x$ approaches a point $c$. The new difficulty is that $x$ can approach $c$ from many directions and along many paths, and $c$ need not be in the domain of $f$. The $\varepsilon$–$\delta$ definition handles all of this at once, and the sequential criterion connects it back to Chapter 3, so every sequence theorem has a function version.

**Sections**

- **Section 4.1, Limits of Functions.** Cluster points, the $\varepsilon$–$\delta$ definition, the sequential criterion, and divergence criteria.
- **Section 4.2, Limit Theorems.** Boundedness near a limit, the algebra of limits, order and limits, and the Squeeze Theorem.
- **Section 4.3, Some Extensions of the Limit Concept.** One-sided limits, infinite limits, and limits at infinity.

**Data thread.** Data are recorded at discrete times and rounded to a fixed precision. Daily temperatures from NOAA GHCN-Daily {cite}`menne_ghcnd_2012` and the monthly Consumer Price Index from FRED {cite}`fred_cpiaucsl` show two "discrete artifacts" that this chapter explains: a function defined only on whole days has no cluster points, so limits of it are not defined; and values held constant between reporting dates, or rounded to a grid, create jumps where left and right limits differ. A continuous model fitted to the data is where limits live.

## Chapter objectives

**You will understand**

- why limits are defined only at cluster points of the domain, and why the value $f(c)$ plays no role in $\lim_{x \to c} f(x)$;
- how the $\varepsilon$–$\delta$ definition and the sequential criterion express the same idea;
- how one-sided limits, infinite limits and limits at infinity extend the definition.

**You will be able to**

- prove limits from the $\varepsilon$–$\delta$ definition by bounding $|f(x) - L|$ and choosing $\delta(\varepsilon)$;
- prove that a limit does not exist, using two sequences with different image limits;
- compute limits with the limit theorems and the Squeeze Theorem, including $\lim_{x \to 0} \frac{\sin x}{x} = 1$;
- find one-sided limits of step functions, and limits at $\pm\infty$ of rational and exponential models;
- explain in Python how rounding and reporting schedules turn continuous quantities into step functions.
