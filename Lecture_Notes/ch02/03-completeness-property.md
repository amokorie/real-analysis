# 2.3 · The Completeness Property of $\R$

<!--PHOTO-->
```{figure} figures/photo_0203.jpg
:alt: A digital weather display reading 39.5 degrees Celsius
:width: 30%
:align: center

Photo: Tangopaso, public domain, via Wikimedia Commons.
```
<!--/PHOTO-->





$\Q$ and $\R$ satisfy the same algebraic and order axioms, so those axioms cannot explain why $\sqrt 2$ exists in $\R$ but not in $\Q$. The missing ingredient is **completeness**: every nonempty set of real numbers that is bounded above has a *least* upper bound. This one property is behind the existence of limits, the Intermediate Value Theorem, the Extreme Value Theorem, and much of what follows.

## 2.3.0 Objectives

**You will understand**

- the difference between an upper bound, a maximum, and a supremum (least upper bound);
- why every nonempty finite set has a maximum, while an infinite bounded set may have a supremum it never reaches;
- that the Completeness Property is an axiom of $\R$, and that $\Q$ fails it.

**You will be able to**

- decide whether a set is bounded above or below, and find its supremum and infimum;
- prove that a number is the supremum of a set using the $\varepsilon$-characterization;
- show that a supremum is unique;
- compute maxima, running records and upper bounds of data in Python, and explain why a sample maximum is not a theoretical supremum.

## 2.3.1 Motivation: the record high

From 1930 to 2024, the highest daily maximum temperature recorded at Atlanta's airport is $41.1^\circ$C, set in 2012 {cite}`ghcnd_v3`. Every finite record has a largest element, so "the record" is simply a maximum. But the questions an analyst cares about are about sets we can never list in full:

- Is there a number that *no* future day will exceed? That is an **upper bound** for an infinite set.
- If there are many upper bounds, is there a *best* one, the smallest? That is a **supremum**.
- Is the supremum actually reached on some day, or only approached? A supremum need not be a maximum.

These questions make sense for any set of real numbers, finite or not. The Completeness Property guarantees that the "best upper bound" always exists when any upper bound exists.

## 2.3.2 Bounds, suprema and infima

```{prf:definition} Bounded sets
:label: def-bounded
Let $S \subseteq \R$ be nonempty.

1. $u \in \R$ is an **upper bound** of $S$ if $s \le u$ for every $s \in S$. If $S$ has an upper bound, it is **bounded above**.
2. $w \in \R$ is a **lower bound** of $S$ if $w \le s$ for every $s \in S$. If $S$ has a lower bound, it is **bounded below**.
3. $S$ is **bounded** if it is bounded above and below. Otherwise it is **unbounded**.
```

If $u$ is an upper bound, so is every number larger than $u$. Upper bounds come in a set, and the interesting question is whether that set has a smallest element.

```{prf:definition} Supremum and infimum
:label: def-sup
Let $S \subseteq \R$ be nonempty.

1. $u$ is the **supremum** (least upper bound) of $S$, written $u = \sup S$, if (i) $u$ is an upper bound of $S$, and (ii) $u \le v$ for every upper bound $v$ of $S$.
2. $w$ is the **infimum** (greatest lower bound) of $S$, written $w = \inf S$, if (i) $w$ is a lower bound of $S$, and (ii) $t \le w$ for every lower bound $t$ of $S$.
```

A set has at most one supremum. If $u_1$ and $u_2$ are both suprema, each is an upper bound, so condition (ii) gives $u_1 \le u_2$ and $u_2 \le u_1$. Hence $u_1 = u_2$.

If $\sup S$ belongs to $S$, it is the **maximum** of $S$. A set can have a supremum without having a maximum.

```{prf:example} Suprema and infima
:label: ex-sup-examples
1. **Finite sets.** If $S = \{s_1, \dots, s_n\}$, then $\sup S = \max S$ and $\inf S = \min S$. (Finding the largest of finitely many numbers takes $n - 1$ comparisons. Exercise 5 asks for an induction proof.)
2. $S := [0, 1]$: $\sup S = 1 = \max S$ and $\inf S = 0 = \min S$.
3. $T := (0, 1)$: $\sup T = 1$ and $\inf T = 0$, but $T$ has no maximum and no minimum. (Proof of $\sup T = 1$ below.)
4. $A := \{1 - \frac1n : n \in \N\} = \{0, \tfrac12, \tfrac23, \tfrac34, \dots\}$: $\inf A = \min A = 0$ and $\sup A = 1$, which is not attained.
5. $\N$ is bounded below with $\inf \N = 1$. It is not bounded above. This fact, the Archimedean Property, is proved in Section 2.4.
6. The empty set has every real number as an upper bound, so it has no *least* upper bound. That is why the definitions require $S \neq \varnothing$.
```

To prove $u = \sup S$, show two things: **nothing in $S$ is above $u$**, and **nothing below $u$ is an upper bound**. The second part is usually written with an $\varepsilon$.

```{prf:lemma} $\varepsilon$-characterization of the supremum
:label: lem-sup-eps
Let $S \subseteq \R$ be nonempty and let $u$ be an upper bound of $S$. Then $u = \sup S$ if and only if for every $\varepsilon > 0$ there is $s_\varepsilon \in S$ with $u - \varepsilon < s_\varepsilon$.
```

**Proof of "$\Leftarrow$".**

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $v$ be any upper bound of $S$. Suppose $v < u$. | Assumption for contradiction |
| 2 | $\varepsilon := u - v > 0$. | Step 1 |
| 3 | There is $s_\varepsilon \in S$ with $u - \varepsilon < s_\varepsilon$, that is, $v < s_\varepsilon$. | Hypothesis, and $u - \varepsilon = v$ |
| 4 | $v$ is not an upper bound of $S$. | Step 3 |
| 5 | Contradiction. So $u \le v$ for every upper bound $v$. | Steps 1 and 4 |
| 6 | $u = \sup S$. | $u$ is an upper bound, and Step 5 is condition (ii) of {prf:ref}`def-sup` |

**Proof of "$\Rightarrow$".** If $u = \sup S$ and $\varepsilon > 0$, then $u - \varepsilon < u$, so $u - \varepsilon$ is not an upper bound. Hence some $s_\varepsilon \in S$ satisfies $s_\varepsilon > u - \varepsilon$. $\blacksquare$

```{prf:example} $\sup (0,1) = 1$ and $\sup\{1 - \tfrac1n\} = 1$
:label: ex-sup-proofs
1. $1$ is an upper bound of $T = (0,1)$. Let $\varepsilon > 0$. If $\varepsilon \ge 1$, take $s_\varepsilon := \frac12$. If $\varepsilon < 1$, take $s_\varepsilon := 1 - \frac{\varepsilon}{2} \in (0, 1)$. In both cases $1 - \varepsilon < s_\varepsilon$. By {prf:ref}`lem-sup-eps`, $\sup T = 1$.
2. For $A = \{1 - \frac1n\}$, $1$ is an upper bound, since $\frac1n > 0$. Given $\varepsilon > 0$, we need $n$ with $1 - \frac1n > 1 - \varepsilon$, that is, $\frac1n < \varepsilon$. Such an $n$ exists by the Archimedean Property (Section 2.4: take any natural number $n > \frac1\varepsilon$). So $\sup A = 1$.
```

## 2.3.3 The Completeness Property

```{prf:axiom} Completeness Property of $\R$ (Supremum Property)
:label: ax-completeness
Every nonempty subset of $\R$ that is bounded above has a supremum in $\R$.
```

Together with the field and order axioms, this completes our description of $\R$. It is a genuine extra assumption: $\Q$ satisfies every field and order axiom but not this one.

```{prf:example} $\Q$ is not complete
:label: ex-q-incomplete
Let $S := \{r \in \Q : r > 0,\ r^2 < 2\}$. It is nonempty ($1 \in S$) and bounded above by $2$, since $r > 2$ gives $r^2 > 4$. Suppose $S$ had a least upper bound $u$ **in $\Q$**. Section 2.4 shows that any least upper bound of this set must satisfy $u^2 = 2$. But no rational number satisfies $u^2 = 2$ ({prf:ref}`thm-sqrt2-irrational`). So, within $\Q$, this bounded set has no least upper bound. $\Q$ has a "hole" at $\sqrt 2$. Completeness says $\R$ has no holes.
```

```{prf:corollary} Infimum Property
:label: cor-inf-property
Every nonempty subset of $\R$ that is bounded below has an infimum in $\R$.
```

*Proof.* If $S$ is bounded below, then $-S := \{-s : s \in S\}$ is bounded above, because multiplying by $-1$ reverses inequalities. Let $u := \sup(-S)$, which exists by completeness. Then $-u = \inf S$: for every $s \in S$, $-s \le u$ gives $-u \le s$, and if $t$ is any lower bound of $S$, then $-t$ is an upper bound of $-S$, so $u \le -t$, that is, $t \le -u$. $\blacksquare$

## 2.3.4 Common mistakes

```{admonition} Common Mistakes
:class: warning
**"The supremum is the largest element."** Only when it belongs to the set. $\sup(0,1) = 1 \notin (0,1)$.

**Proving only that $u$ is an upper bound.** $5$ is an upper bound of $(0, 1)$ but not its supremum. You must also show that nothing smaller works, usually with {prf:ref}`lem-sup-eps`.

**Choosing $s_\varepsilon$ outside the set.** In the $\varepsilon$-argument, $s_\varepsilon$ must belong to $S$. For $(0,1)$ and $\varepsilon = 3$, the number $1 - \varepsilon = -2$ is not in $(0,1)$, which is why the example picks $\frac12$ when $\varepsilon \ge 1$.

**Treating the sample maximum as the supremum of the process.** The maximum of 95 years of data is the supremum of *those 95 numbers*. It says nothing on its own about the supremum of all possible future values. Records get broken: in this station's 1930–2024 record, the running maximum rose in 1980 and again in 2012.

**Forgetting nonemptiness.** $\sup \varnothing$ does not exist in $\R$.
```

## 2.3.5 Quick Check

1. Find $\sup$, $\inf$, $\max$, $\min$ (if they exist) of $S = \{x : 2 < x \le 5\}$.
2. Find $\sup$ and $\inf$ of $\{(-1)^n : n \in \N\}$ and of $\{\frac{1}{n} : n \in \N\}$.
3. If $u$ is an upper bound of $S$ and $u \in S$, must $u = \sup S$?
4. Give a nonempty set that is bounded below but not above.

````{admonition} Answers to Quick Checks
:class: dropdown
1. $\sup = \max = 5$; $\inf = 2$; no minimum.
2. $\{(-1)^n\} = \{-1, 1\}$: $\sup = 1$, $\inf = -1$, both attained. $\{1/n\}$: $\sup = \max = 1$; $\inf = 0$, not attained (proved in Section 2.4).
3. Yes. Any upper bound $v$ satisfies $u \le v$ because $u \in S$. So $u$ is the least upper bound, and it is also the maximum.
4. $\N$, or $[0, \infty)$.
````

## 2.3.6 Now do it in Python

The sheet `annual_1930_2024` of the NOAA Atlanta workbook {cite}`ghcnd_v3` has, for each year, the highest daily maximum (`TMAX_max_C`), the lowest daily minimum (`TMIN_min_C`), the mean daily maximum, and the number of days with a recorded maximum.

```python
import pandas as pd

a = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="annual_1930_2024")

# 1. A finite set always contains its supremum: sup = max
S = a["TMAX_max_C"]
rec = a.loc[S == S.max(), "Year"].tolist()
print("sup of annual maxima 1930-2024 =", S.max(), "C, attained in", rec)
print("inf of annual minima 1930-2024 =", a["TMIN_min_C"].min(), "C, attained in",
      a.loc[a["TMIN_min_C"] == a["TMIN_min_C"].min(), "Year"].tolist())

# 2. Upper bounds: every u >= max S is an upper bound; nothing smaller is
u = S.max()
print("u is an upper bound:", bool((S <= u).all()), "| u - 0.1 is not:", bool((S <= u - 0.1).all()))

# 3. Running record R_n = max(S_1..S_n): nondecreasing; when does it change?
R = S.cummax()
changes = a.loc[R.diff().fillna(1) > 0, ["Year", "TMAX_max_C"]]
print("years setting a new record:", changes["Year"].tolist())

# 4. A set whose supremum is NOT attained: A = {1 - 1/n : n in N}
vals = [1 - 1 / n for n in range(1, 10**6 + 1)]
print("max over n <= 10^6 of 1 - 1/n:", max(vals), "| equals 1?", max(vals) == 1)

# 5. Missing data documentation: years with fewer than 365 TMAX values
print("years with < 365 days of TMAX:", a.loc[a["Days"] < 365, ["Year", "Days"]].values.tolist())
```

Output:

```text
sup of annual maxima 1930-2024 = 41.1 C, attained in [2012]
inf of annual minima 1930-2024 = -22.2 C, attained in [1985]
u is an upper bound: True | u - 0.1 is not: False
years setting a new record: [1930, 1980, 2012]
max over n <= 10^6 of 1 - 1/n: 0.999999 | equals 1? False
years with < 365 days of TMAX: [[1941, 364]]
```

**Reading the output.**

- For the finite set of 95 annual maxima, the supremum is the maximum, $41.1^\circ$C, attained in 2012. The infimum of the annual minima is $-22.2^\circ$C, attained in 1985.
- $41.1$ is an upper bound, and $41.1 - 0.1$ is not. The data are recorded on a grid, so here a gap of one recording step is enough to show that nothing smaller is an upper bound. For an arbitrary set, {prf:ref}`lem-sup-eps` needs *every* $\varepsilon > 0$.
- The running record $R_n = \max\{S_1, \dots, S_n\}$ only changed in 1980 and 2012, after the first year. A nondecreasing sequence of records is exactly the kind of sequence studied in Section 3.3.
- For $A = \{1 - \frac1n\}$, even a million terms give a maximum of $0.999999$, never $1$. A computer can show values approaching the supremum, but it cannot show that $1$ is the supremum. That takes {prf:ref}`lem-sup-eps` and the Archimedean Property.
- One year, 1941, has 364 days of data instead of 365. Its annual maximum is the maximum of a slightly smaller set. Removing elements can lower a supremum but never raise it (Exercise 8), so any missing day could only make 1941's recorded maximum an *underestimate*. Documenting missingness is part of reporting a supremum honestly.

```{admonition} Data Science Connection
:class: tip
**Sample extremes are not population bounds.** `max()` on a dataset returns a maximum, which always exists for finite data. Questions about what values are *possible*, such as design limits, worst cases, or tail risk, are questions about suprema of sets we never observe in full. Extreme-value statistics, safety margins in engineering, and "worst-case" guarantees in algorithms all live in this gap between a sample maximum and a supremum. When data are missing, the observed maximum can only underestimate the true maximum over the full period. That is why NOAA's quality flags and day counts matter, which is the *Data Curation* practice of the AUC framework {cite}`auc_dsa_framework`.
```

```{admonition} Looking Ahead
:class: seealso
Section 2.4 uses completeness to prove that $\N$ is unbounded (the Archimedean Property), that $\sqrt 2$ exists in $\R$, and that between any two real numbers there is a rational one. Section 3.3 uses it to prove that a bounded monotone sequence converges, to its supremum.
```

## 2.3.7 Exercises

### Quick Check

1. Find $\sup$ and $\inf$ of $\left\{\frac{n}{n+1} : n \in \N\right\}$, and say which are attained.
2. Let $S := \{x \in \R : x^2 < 9\}$. Find $\sup S$ and $\inf S$.

````{admonition} Answers
:class: dropdown
1. $\inf = \min = \frac12$ (at $n = 1$); $\sup = 1$, not attained, because $\frac{n}{n+1} = 1 - \frac{1}{n+1}$.
2. $S = (-3, 3)$: $\sup S = 3$, $\inf S = -3$.
````

### Basic Practice

3. Let $S := \{1 - \frac{(-1)^n}{n} : n \in \N\}$. List the first six elements, then find $\sup S$ and $\inf S$.
4. Prove that $\inf\{\frac1n : n \in \N\} = 0$, assuming the Archimedean Property.
5. Prove by induction on $n$ that every set of $n \ge 1$ real numbers has a maximum.
6. State the $\varepsilon$-characterization of the infimum, and prove it.

````{admonition} Solution to Exercise 3
:class: dropdown
Elements: $n = 1$: $2$; $n = 2$: $\frac12$; $n = 3$: $\frac43$; $n = 4$: $\frac34$; $n = 5$: $\frac65$; $n = 6$: $\frac56$. Odd $n$ give $1 + \frac1n \le 2$, and even $n$ give $1 - \frac1n \ge \frac12$. So $\sup S = \max S = 2$ and $\inf S = \min S = \frac12$.
````

### Intermediate Practice

7. Let $S$ be nonempty and bounded above, and let $a \in \R$. Show that $\sup\{a + s : s \in S\} = a + \sup S$.
8. Let $\varnothing \ne A \subseteq B$ with $B$ bounded above. Prove $\sup A \le \sup B$.
9. Let $S$ be nonempty and bounded, and let $b < 0$. Show that $\sup\{bs : s \in S\} = b \inf S$.
10. Let $S$ be nonempty and bounded above, and let $u = \sup S$. Show that if $u \notin S$, then for every $\varepsilon > 0$ the interval $(u - \varepsilon, u)$ contains *infinitely many* elements of $S$.

### Valid or invalid argument?

11. *"Claim: $\sup(0, 1) = 1$. Proof: $1$ is an upper bound, and for every $\varepsilon > 0$ the number $1 - \varepsilon/2$ is in $(0,1)$ and bigger than $1 - \varepsilon$."* Valid? If not, repair it.

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid as written**: for $\varepsilon \ge 2$, the number $1 - \varepsilon/2 \le 0$ is not in $(0,1)$. Repair: handle $\varepsilon \ge 1$ separately (use $\frac12$), or choose $s_\varepsilon := \max\{\frac12, 1 - \frac{\varepsilon}{2}\}$, which is always in $(0,1)$ and larger than $1 - \varepsilon$.
````

### Counterexample hunt

12. Find (a) a bounded set with a supremum but no maximum and an infimum but no minimum; (b) an infinite set with a maximum; (c) sets $A, B$ with $\sup(A \cap B) < \min\{\sup A, \sup B\}$.

### Is it true?

13. Decide, and prove or disprove: (a) If $\sup A < \sup B$, then some element of $B$ is an upper bound of $A$. (b) If every element of $A$ is less than every element of $B$, then $\sup A \le \inf B$. (c) In part (b), $\sup A < \inf B$.

### Python Practice

14. For each decade 1930–1939, ..., 2015–2024 (the last one has 10 years), compute the supremum of the annual maxima. Is the sequence of decade suprema monotone?
15. Using the daily sheet, compute for each year the infimum of TMIN, and find the year with the largest such infimum (the mildest coldest night).

### Challenge

16. Let $S$ and $T$ be nonempty sets bounded above, and $S + T := \{s + t : s \in S, t \in T\}$. Prove $\sup(S + T) = \sup S + \sup T$.
17. Prove that every nonempty subset of $\Z$ that is bounded above has a maximum. *(Hint: the supremum exists; use $u - 1 < s$ for some $s$ and the fact that integers differ by at least 1.)*

## 2.3.8 Say it out loud

```{admonition} Say it out loud
:class: note
A reporter writes, "Atlanta's maximum possible temperature is $41.1^\circ$C, the 2012 record." Explain the difference between a sample maximum, an upper bound, and a supremum, and say what would have to be true for the reporter's sentence to be correct. Then explain, without symbols, what the $\varepsilon$-characterization of a supremum says.
```

## 2.3.9 Summary

An upper bound of $S$ is a number at least as large as every element of $S$. The supremum is the least upper bound, and it is unique when it exists. It belongs to $S$ exactly when $S$ has a maximum. The $\varepsilon$-characterization says that an upper bound $u$ is $\sup S$ if and only if every $u - \varepsilon$ is exceeded by some element of $S$. The Completeness Property, an axiom, says every nonempty subset of $\R$ that is bounded above has a supremum. It implies the Infimum Property, and it is what separates $\R$ from $\Q$. Finite sets always attain their supremum. Infinite bounded sets may not, as $\{1 - \frac1n\}$ shows. In data, a record high is a sample maximum, records change over time, and missing observations can only lower an observed maximum.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §2.3, "The Completeness Property of $\R$," pp. 36–40 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §2.5, "Upper and Lower Bounds," pp. 46–51 {cite}`davidson_donsig_2002`.
