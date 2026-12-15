# 1.3 · Finite and Infinite Sets

<!--PHOTO-->
```{figure} figures/photo_0103.jpg
:alt: Wooden library card catalog drawers with one drawer pulled open
:width: 47%
:align: center

Photo: Dr. Marcus Gossler, CC BY-SA 3.0, via Wikimedia Commons.
```
<!--/PHOTO-->





How many elements does a set have? For a data table the answer is a number: the CDC single-race table of Section 1.1 has 48 keys. For $\N$, $\Z$, $\Q$ and $\R$ the question is subtler. The tool that answers it is the bijection from Section 1.1. Two sets have the same size exactly when their elements can be matched one-to-one. With that single idea we will show that $\N$, the even numbers, $\N \times \N$ and $\Q$ all have the same size, while the collection of all subsets of $\N$ is strictly larger.

## 1.3.0 Objectives

**You will understand**

- that "having $n$ elements" means "in bijection with $\{1, \dots, n\}$," and why this number is well defined;
- the difference between finite, countably infinite (denumerable), and uncountable sets;
- why an infinite set can be in bijection with a proper subset of itself, something no finite set allows.

**You will be able to**

- prove a set is denumerable by writing down an explicit bijection with $\N$;
- use the facts that subsets, images and countable unions of countable sets are countable;
- explain the diagonal counting of $\N \times \N$, and why $\Q$ is countable;
- state and prove Cantor's Theorem that no set maps onto its power set;
- encode two-part data keys as single integers with the pairing function, in Python.

## 1.3.1 Motivation: one integer per key

Databases like single integer IDs. The CDC table has composite keys (year, group). If we number the 8 years $1, \dots, 8$ and the 6 groups $1, \dots, 6$, each key becomes a pair $(m, n)$ of natural numbers. Is there a formula that turns *every* pair $(m, n) \in \N \times \N$ into a different natural number, and uses up all of $\N$ in doing so? Such a formula is a bijection $\N \times \N \to \N$. If it exists, then the "two-dimensional" set $\N \times \N$ has exactly as many elements as the "one-dimensional" set $\N$. It does exist (Theorem {prf:ref}`thm-nxn`), and Python will use it to give each CDC key its own ID.

## 1.3.2 Finite sets

Write $\N_n := \{1, 2, \dots, n\}$ for $n \in \N$.

```{prf:definition} Finite and infinite sets
:label: def-finite
1. The empty set has $0$ elements.
2. For $n \in \N$, a set $S$ has $n$ elements if there is a bijection from $\N_n$ onto $S$.
3. $S$ is **finite** if it is empty or has $n$ elements for some $n \in \N$. Otherwise $S$ is **infinite**.
```

A bijection $\N_n \to S$ is just a numbering of the elements of $S$ as $s_1, s_2, \dots, s_n$ with no repeats and nothing left out. This is what counting is.

For this definition to make sense, a set cannot have both $m$ and $n$ elements with $m \neq n$. That fact rests on the following lemma, a statement that is "obvious" but needs a proof.

```{prf:lemma} Pigeonhole lemma
:label: lem-pigeonhole
For all $m, n \in \N$, if $m > n$ there is no injection from $\N_m$ into $\N_n$.
```

*Proof by induction on $n$.* For $n = 1$: if $m > 1$, any map $\N_m \to \N_1 = \{1\}$ sends $1$ and $2$ to the same place, so it is not injective.

Assume the lemma for $n = k$, and suppose $m > k + 1$ and $f : \N_m \to \N_{k+1}$ is injective. We build an injection of $\N_{m-1}$ into $\N_k$. If $k + 1$ is not a value of $f$ on $\N_{m-1}$, restrict $f$ to $\N_{m-1}$. Otherwise exactly one $j \le m - 1$ has $f(j) = k + 1$. Swap: define $g := f$ on $\N_{m-1}$ except $g(j) := f(m)$. Since $f$ is injective, $f(m) \neq k + 1$, so $g$ maps into $\N_k$, and $g$ is still injective. Either way, $\N_{m-1}$ injects into $\N_k$ with $m - 1 > k$, which contradicts the induction hypothesis. $\blacksquare$

```{prf:theorem} Uniqueness of the number of elements
:label: thm-unique-count
If $S$ has $m$ elements and also has $n$ elements, then $m = n$.
```

*Proof.* Let $f : \N_m \to S$ and $g : \N_n \to S$ be bijections. If $m > n$, then $g^{-1} \circ f : \N_m \to \N_n$ is an injection (a composite of injections, Theorem {prf:ref}`thm-compose-jections`), contradicting the pigeonhole lemma. If $m < n$, swap the roles of $f$ and $g$. Hence $m = n$. $\blacksquare$

```{prf:theorem} $\N$ is infinite
:label: thm-n-infinite
The set $\N$ is infinite.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $\N$ is finite, with $n$ elements. | Assumption for contradiction ($\N \neq \varnothing$) |
| 2 | There is a bijection $f : \N_n \to \N$. | Definition of "has $n$ elements" |
| 3 | $\N_{n+1} \subseteq \N$, so the inclusion map $\iota: \N_{n+1} \to \N$ is injective. | $\iota(x) := x$ |
| 4 | $f^{-1} \circ \iota : \N_{n+1} \to \N_n$ is injective. | Composite of injections |
| 5 | Contradiction with the pigeonhole lemma, since $n + 1 > n$. | {prf:ref}`lem-pigeonhole` |
| 6 | $\N$ is infinite. | Step 1 is false |

$\blacksquare$

The next facts follow from the definitions and induction. Their proofs are Exercises 3 and 4.

```{prf:theorem} Arithmetic of finite sets
:label: thm-finite-arith
1. If $A$ has $m$ elements, $B$ has $n$ elements, and $A \cap B = \varnothing$, then $A \cup B$ has $m + n$ elements.
2. If $A$ has $m \ge 1$ elements and $c \in A$, then $A \setminus \{c\}$ has $m - 1$ elements.
3. Every subset of a finite set is finite. If $T \subseteq S$ and $S$ is finite, then $T$ has at most as many elements as $S$.
4. If $C$ is infinite and $B$ is finite, then $C \setminus B$ is infinite. In particular, every superset of an infinite set is infinite.
```

## 1.3.3 Countable sets

```{prf:definition} Denumerable and countable
:label: def-countable
1. A set $S$ is **denumerable** (or *countably infinite*) if there is a bijection from $\N$ onto $S$.
2. $S$ is **countable** if it is finite or denumerable.
3. $S$ is **uncountable** if it is not countable.
```

A bijection $\N \to S$ lists the elements of $S$ as an infinite sequence $s_1, s_2, s_3, \dots$ in which every element appears exactly once.

```{prf:example} Denumerable sets
:label: ex-denumerable
1. **Even numbers.** $E := \{2n : n \in \N\}$ is denumerable via $f(n) := 2n$. Here $E$ is a *proper* subset of $\N$ of the same size. By the pigeonhole lemma, no finite set can do this.
2. **The integers.** $\Z$ is denumerable via the zig-zag listing $0, 1, -1, 2, -2, 3, -3, \dots$. As a formula,

   $$
   h(n) := \begin{cases} \dfrac{n}{2} & n \text{ even}, \\[4pt] -\dfrac{n-1}{2} & n \text{ odd}. \end{cases}
   $$

   Then $h(1) = 0$, $h(2) = 1$, $h(3) = -1$, $h(4) = 2$, and so on. The even inputs fill the positive integers and the odd inputs fill $0$ and the negatives, each exactly once.
3. **A union of two denumerable sets.** If $A = \{a_1, a_2, \dots\}$ and $B = \{b_1, b_2, \dots\}$ are disjoint and denumerable, interleave them: $a_1, b_1, a_2, b_2, \dots$. This is the idea behind the $\Z$ example.
```

```{prf:theorem} $\N \times \N$ is denumerable
:label: thm-nxn
The map $\psi : \N \times \N \to \N$ given by

$$
\psi(m, n) := \frac{(m + n - 2)(m + n - 1)}{2} + m
$$

is a bijection.
```

*Idea of the proof.* Arrange $\N \times \N$ in an infinite grid. The $d$-th diagonal is $\{(m, n) : m + n - 1 = d\}$. It contains $d$ pairs: $(1, d), (2, d-1), \dots, (d, 1)$. Count the diagonals in order, and along each diagonal count by increasing $m$. Before diagonal $d$ there are $1 + 2 + \dots + (d - 1) = \frac{(d-1)d}{2}$ pairs (Example {prf:ref}`ex-sum-n`), so the pair $(m, n)$ on diagonal $d$ receives number $\frac{(d-1)d}{2} + m$. With $d = m + n - 1$, this is the formula for $\psi$.

*Bijective.* The numbers given to diagonal $d$ are $\frac{(d-1)d}{2} + 1, \dots, \frac{(d-1)d}{2} + d = \frac{d(d+1)}{2}$. That is a block of $d$ consecutive integers. Consecutive blocks fit together with no gap or overlap: the block for $d$ ends at $\frac{d(d+1)}{2}$, and the block for $d + 1$ starts at $\frac{d(d+1)}{2} + 1$. So every natural number lies in exactly one block, at exactly one position, and therefore comes from exactly one pair. $\blacksquare$

The first values are $\psi(1,1) = 1$, $\psi(1,2) = 2$, $\psi(2,1) = 3$, $\psi(1,3) = 4$, $\psi(2,2) = 5$, $\psi(3,1) = 6$. Python checks the first 20,100 values below.

Most countability proofs reduce to three facts. Their proofs use the same ideas as above (Exercises 9 and 10).

```{prf:theorem} Working with countable sets
:label: thm-countable-tools
1. **Subsets.** Every subset of a countable set is countable.
2. **Equivalent tests.** For a nonempty set $S$, these are equivalent: (a) $S$ is countable; (b) there is a surjection of $\N$ onto $S$; (c) there is an injection of $S$ into $\N$.
3. **Countable unions.** If $A_m$ is countable for each $m \in \N$, then $\bigcup_{m=1}^\infty A_m$ is countable.
```

Part 2 is the workhorse. To show a set is countable, it is enough to *list* it, possibly with repeats (a surjection from $\N$), or to *encode* it injectively into $\N$.

```{prf:theorem} $\Q$ is denumerable
:label: thm-q-countable
The set $\Q$ of rational numbers is denumerable.
```

**Proof.**

| Step | Statement | Reason |
|---|---|---|
| 1 | Define $g : \N \times \N \to \Q^{+}$ by $g(m, n) := m/n$. | Every positive rational is $m/n$ for some $m, n \in \N$ |
| 2 | $g$ is surjective (it is not injective: $g(1,2) = g(2,4)$). | Step 1 |
| 3 | $g \circ \psi^{-1} : \N \to \Q^{+}$ is surjective. | $\psi^{-1}$ is a bijection ({prf:ref}`thm-nxn`); a composite of surjections is surjective |
| 4 | $\Q^{+}$ is countable. | {prf:ref}`thm-countable-tools`, part 2(b) |
| 5 | $\Q^{-} := \{-x : x \in \Q^{+}\}$ is countable. | $x \mapsto -x$ is a bijection $\Q^{+} \to \Q^{-}$ |
| 6 | $\Q = \Q^{-} \cup \{0\} \cup \Q^{+}$ is countable. | {prf:ref}`thm-countable-tools`, part 3 |
| 7 | $\Q$ is infinite, since $\N \subseteq \Q$. | {prf:ref}`thm-finite-arith`, part 4 |
| 8 | $\Q$ is denumerable. | Steps 6 and 7 |

$\blacksquare$

The rationals are spread densely through the number line, with infinitely many between any two of them. Yet they can be listed in a single sequence. Size and spread are different things.

## 1.3.4 Cantor's Theorem: a set smaller than its power set

The **power set** $\mathcal{P}(A)$ is the set of all subsets of $A$. If $A$ has $n$ elements, then $\mathcal{P}(A)$ has $2^n$ (Exercise 6). For infinite sets the statement becomes: $\mathcal{P}(A)$ is always strictly bigger than $A$.

```{prf:theorem} Cantor's Theorem
:label: thm-cantor
For any set $A$, there is no surjection of $A$ onto $\mathcal{P}(A)$.
```

**Proof.**

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $\varphi : A \to \mathcal{P}(A)$ be any function. | We show $\varphi$ is not surjective |
| 2 | Define $D := \{a \in A : a \notin \varphi(a)\}$. | $D \subseteq A$, so $D \in \mathcal{P}(A)$ |
| 3 | Suppose $D = \varphi(a_0)$ for some $a_0 \in A$. | Assumption for contradiction |
| 4 | If $a_0 \in D$, then $a_0 \notin \varphi(a_0) = D$. | Definition of $D$; Step 3 |
| 5 | If $a_0 \notin D$, then $a_0 \notin \varphi(a_0)$, so $a_0 \in D$. | Step 3; definition of $D$ |
| 6 | Both cases are impossible. | Steps 4 and 5 |
| 7 | $D$ is not in the range of $\varphi$, so $\varphi$ is not surjective. | Steps 3–6 |

$\blacksquare$

With $A = \N$, Cantor's Theorem gives an **uncountable** set, $\mathcal{P}(\N)$. Chapter 2 shows that $\R$ is uncountable too, using the same diagonal idea.

## 1.3.5 Common mistakes

```{admonition} Common Mistakes
:class: warning
**"Infinite sets all have the same size."** $\N$ and $\mathcal{P}(\N)$ are both infinite, and Cantor's Theorem shows they differ in size.

**"A proper subset is smaller."** That is true for finite sets only. The even numbers are a proper subset of $\N$ of the same size.

**Listing without covering.** To show $S$ is countable by listing it, every element of $S$ must appear somewhere at a *finite* position. The list "all positive rationals with numerator 1, then those with numerator 2, ..." never reaches $2/1$, because the first block is already infinite.

**Confusing "dense" with "uncountable."** $\Q$ is dense in $\R$ (Chapter 2) and still countable.

**Forgetting that the map must be well defined.** "Send $m/n$ to $\psi(m, n)$" is not a function on $\Q^{+}$, because $\tfrac12 = \tfrac24$ would have two images. Either use lowest terms, or go the other way with a surjection *from* $\N \times \N$, as in the proof above.
```

## 1.3.6 Quick Check

1. Give an explicit bijection from $\N$ onto $\{5, 6, 7, \dots\}$.
2. Is the set of keys in the CDC single-race table finite, denumerable, or uncountable? How many elements does it have?
3. Compute $\psi(3, 4)$ and find the pair with $\psi(m, n) = 12$.
4. How many subsets does a set with 3 elements have? List them for $\{a, b, c\}$.

````{admonition} Answers to Quick Checks
:class: dropdown
1. $f(n) := n + 4$.
2. Finite, with $8 \times 6 = 48$ elements.
3. $\psi(3,4) = \frac{5 \cdot 6}{2} + 3 = 18$. For $12$: diagonal $5$ covers $11$ to $15$, so $12$ is position $m = 2$ on it, and $n = 5 + 1 - 2 = 4$. The pair is $(2, 4)$.
4. $2^3 = 8$: $\varnothing$, $\{a\}$, $\{b\}$, $\{c\}$, $\{a,b\}$, $\{a,c\}$, $\{b,c\}$, $\{a,b,c\}$.
````

## 1.3.7 Now do it in Python

```python
from fractions import Fraction
import pandas as pd

df = pd.read_excel("data/cdc_wonder_infant_mortality_2007_2024.xlsx", sheet_name="single_race")
df = df[df["MotherSingleRace"] != "Not Available"].reset_index(drop=True)

# 1. Index the finite key sets by initial segments {1, ..., n} of N
years = sorted(df["Year"].unique())
groups = sorted(df["MotherSingleRace"].unique())
year_ix = {y: i + 1 for i, y in enumerate(years)}       # bijection Years -> {1..8}
group_ix = {g: j + 1 for j, g in enumerate(groups)}     # bijection Groups -> {1..6}
print("|Years| =", len(years), "| |Groups| =", len(groups), "| |keys| =", len(df))

# 2. The diagonal pairing psi: N x N -> N
def psi(m, n):
    return (m + n - 2) * (m + n - 1) // 2 + m

def psi_inv(k):
    d = 1                                   # find the diagonal m + n - 1 = d containing k
    while d * (d + 1) // 2 < k:
        d += 1
    m = k - (d - 1) * d // 2
    return m, d + 1 - m

block = [(m, n) for m in range(1, 201) for n in range(1, 201)]
codes = [psi(m, n) for m, n in block]
print("psi injective on a 200x200 block:", len(set(codes)) == len(codes))
print("psi_inv(psi(m,n)) == (m,n) on the block:", all(psi_inv(psi(m, n)) == (m, n) for m, n in block))
print("psi hits every k in 1..20100:", set(range(1, 20101)) <= set(codes))
print("first codes:", [(k, psi_inv(k)) for k in range(1, 11)])

# 3. One integer ID per CDC key
ids = {(r.Year, r.MotherSingleRace): psi(year_ix[r.Year], group_ix[r.MotherSingleRace])
       for r in df.itertuples()}
print("distinct IDs:", len(set(ids.values())), "| largest ID:", max(ids.values()))
print("ID of (2024, 'White'):", ids[(2024, "White")], "-> decodes to", psi_inv(ids[(2024, "White")]))

# 4. Every rate is a rational number
r = df.iloc[0]
exact = Fraction(int(r.Deaths) * 1000, int(r.Births))
print(f"{r.Year} {r.MotherSingleRace}: exact rate = {exact} = {float(exact):.6f}; reported {r.RatePer1000}")
diffs = [abs(float(Fraction(int(x.Deaths) * 1000, int(x.Births))) - x.RatePer1000) for x in df.itertuples()]
print("largest |exact - reported| over all 48 rows:", round(max(diffs), 6))

# 5. Subsets of the key set (all possible filters)
print("number of subsets of the 48 keys: 2**48 =", 2 ** 48)
```

Output:

```text
|Years| = 8 | |Groups| = 6 | |keys| = 48
psi injective on a 200x200 block: True
psi_inv(psi(m,n)) == (m,n) on the block: True
psi hits every k in 1..20100: True
first codes: [(1, (1, 1)), (2, (1, 2)), (3, (2, 1)), (4, (1, 3)), (5, (2, 2)), (6, (3, 1)), (7, (1, 4)), (8, (2, 3)), (9, (3, 2)), (10, (4, 1))]
distinct IDs: 48 | largest ID: 86
ID of (2024, 'White'): 86 -> decodes to (8, 6)
2017 American Indian or Alaska Native: exact rate = 157000/18191 = 8.630642; reported 8.63
largest |exact - reported| over all 48 rows: 0.004889
number of subsets of the 48 keys: 2**48 = 281474976710656
```

**Reading the output.**

- The 48 keys are a finite set, numbered by the bijections $\text{Years} \to \N_8$ and $\text{Groups} \to \N_6$.
- On the $200 \times 200$ block, $\psi$ gives 40,000 different codes, decodes correctly, and uses every integer from $1$ to $20{,}100 = \frac{200 \cdot 201}{2}$, which is all of the first 200 diagonals. That is the structure in the proof of {prf:ref}`thm-nxn`, seen numerically. (A check on finitely many pairs is not a proof. The proof is the block argument above.)
- Each CDC key gets its own ID between 1 and 86. The IDs are not consecutive, because $\psi$ numbers the whole infinite grid, not just our $8 \times 6$ corner. The encoding can be decoded, so no information is lost.
- Each rate is a rational number, deaths $\times 1000$ / births, so the set of all possible rates is a subset of $\Q$ and is countable. The reported rates are rounded to two decimals. The largest gap between exact and reported values is $0.0049$, under the rounding limit $0.005$.
- There are $2^{48} \approx 2.8 \times 10^{14}$ possible filters (subsets) of just 48 keys. For an infinite key set, Cantor's Theorem says the filters cannot even be listed.

```{admonition} Data Science Connection
:class: tip
**Encoding keys.** Pairing functions like $\psi$ turn composite keys into single integers without collisions. Hash functions do something similar but give up injectivity, accepting rare collisions for speed. Knowing the difference matters when a duplicate ID would merge two different people's records.

**Finite data, infinite models.** Every dataset is finite, and every recorded measurement is a rational number with finitely many digits. Real analysis works on $\R$, which (as Chapter 2 shows) is uncountable. Much of this course is about when conclusions drawn from the countable, finite world of data carry over to the continuum, and when they do not.
```

```{admonition} Looking Ahead
:class: seealso
Chapter 2 builds the real numbers from their algebraic, order, and completeness properties. Completeness is the property $\Q$ lacks, and it is what makes $\R$ uncountable and makes limits exist.
```

## 1.3.8 Exercises

### Quick Check

1. Give an explicit bijection from $\N$ onto the set of odd integers greater than $20$.
2. Show that $\{3k : k \in \Z\}$ is denumerable.

````{admonition} Answers
:class: dropdown
1. $f(n) := 2n + 19$ gives $21, 23, 25, \dots$. It is injective since $2n + 19 = 2m + 19$ forces $n = m$, and every odd $p > 20$ equals $f\big(\frac{p - 19}{2}\big)$ with $\frac{p-19}{2} \in \N$.
2. Compose the bijection $h : \N \to \Z$ of Example {prf:ref}`ex-denumerable` with $k \mapsto 3k$, which is a bijection $\Z \to 3\Z$.
````

### Basic Practice

3. Prove part 1 of {prf:ref}`thm-finite-arith`. *(Hint: from bijections $f : \N_m \to A$ and $g : \N_n \to B$, define $h(i) := f(i)$ for $i \le m$ and $h(i) := g(i - m)$ for $m < i \le m + n$.)*
4. Prove part 4 of {prf:ref}`thm-finite-arith` using part 1.
5. Find $\psi(4, 7)$, and find the pair $(m, n)$ with $\psi(m, n) = 50$.
6. Prove by induction on $n$ that a set with $n$ elements has $2^n$ subsets.

````{admonition} Solution to Exercise 5
:class: dropdown
$\psi(4,7) = \frac{9 \cdot 10}{2} + 4 = 49$. For $50$: $\frac{9 \cdot 10}{2} = 45 < 50 \le 55 = \frac{10 \cdot 11}{2}$, so $50$ is on diagonal $d = 10$ at position $m = 50 - 45 = 5$, and $n = 10 + 1 - 5 = 6$. Check: $\psi(5, 6) = 45 + 5 = 50$.
````

### Intermediate Practice

7. Prove that if $S$ and $T$ are denumerable, then $S \times T$ is denumerable.
8. Prove that the set of all finite subsets of $\N$ is countable. *(Hint: write it as $\bigcup_n \mathcal{F}_n$, where $\mathcal{F}_n$ is the set of subsets of $\N_n$.)*
9. Prove part 1 of {prf:ref}`thm-countable-tools`.
10. Prove the implication (c) $\Rightarrow$ (a) in part 2 of {prf:ref}`thm-countable-tools`. *(Hint: an injection $S \to \N$ is a bijection onto its image, which is a subset of $\N$.)*

### Valid or invalid argument?

11. *"Claim: $\Q^{+}$ is uncountable. Proof: between any two positive rationals there is another one, so we can never list them in increasing order. Hence there is no bijection with $\N$."* Is the argument valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** It shows only that there is no bijection with $\N$ that *preserves order*. A countability proof may list the elements in any order at all, and the diagonal listing does exactly that. The conclusion is false ({prf:ref}`thm-q-countable`).
````

### Counterexample hunt

12. (a) Find an infinite collection of finite sets whose union is infinite. (b) Find a sequence of infinite sets $A_1 \supseteq A_2 \supseteq \cdots$ whose intersection is empty. (c) Find denumerable sets $A, B$ with $A \setminus B$ finite but nonempty.

````{admonition} Possible answers
:class: dropdown
(a) $A_n := \{n\}$; the union is $\N$. (b) $A_n := \{k \in \N : k \ge n\}$. (c) $A := \N$, $B := \{k \in \N : k \ge 4\}$; then $A \setminus B = \{1, 2, 3\}$.
````

### Is it true?

13. Decide, and prove or disprove: (a) The set of all functions from $\N_2$ to $\N$ is countable. (b) The set of all functions from $\N$ to $\{0, 1\}$ is countable. *(Hint for (b): such a function is the same thing as a subset of $\N$.)*

### Python Practice

14. Write `psi_inv` without a loop, using the quadratic formula to find the diagonal $d$ containing $k$. Check that it agrees with the loop version for $k = 1, \dots, 100{,}000$.
15. Using the `bridged_race_hispanic` sheet, build integer IDs for its (year, category) keys with $\psi$. How many keys are there, and what is the largest ID?

### Challenge

16. Prove that $\psi$ in {prf:ref}`thm-nxn` is a bijection with full algebraic detail: show injectivity by comparing diagonals, and show surjectivity by finding the diagonal for an arbitrary $k$.
17. Prove that if $A$ is denumerable and $B$ is finite, then $A \cup B$ is denumerable.

## 1.3.9 Say it out loud

```{admonition} Say it out loud
:class: note
A hotel with rooms numbered $1, 2, 3, \dots$ is full. Explain to a classmate how the hotel can fit one new guest, then infinitely many new guests (one per natural number), using only the ideas of this section. Then explain why Cantor's Theorem means that some infinite crowds can *never* fit.
```

## 1.3.10 Summary

A set has $n$ elements when it is in bijection with $\N_n = \{1, \dots, n\}$. By the pigeonhole lemma this number is unique, and $\N$ is infinite. Subsets of finite sets are finite. A set is denumerable when it is in bijection with $\N$, and countable when it is finite or denumerable. Infinite sets can match proper subsets of themselves, for example $\N$ and the even numbers. The diagonal map $\psi(m, n) = \frac{(m+n-2)(m+n-1)}{2} + m$ is a bijection of $\N \times \N$ onto $\N$. Countability is preserved by subsets, images and countable unions, and a nonempty set is countable exactly when $\N$ maps onto it, or exactly when it injects into $\N$. Hence $\Z$ and $\Q$ are denumerable. Cantor's Theorem says no set maps onto its power set, so $\mathcal{P}(\N)$ is uncountable. In data terms, $\psi$ encodes composite keys as single IDs without collisions, and every recorded rate is a rational number.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §1.3, "Finite and Infinite Sets," pp. 16–22 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §2.8, "Appendix: Cardinality," pp. 60–65 {cite}`davidson_donsig_2002`.
