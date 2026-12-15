# 1.1 · Sets and Functions

<!--PHOTO-->
```{figure} figures/photo_0101.jpg
:alt: A newborn baby held by gloved hands seconds after birth
:width: 59%
:align: center

Photo: Ernest F, CC BY-SA 3.0, via Wikimedia Commons.
```
<!--/PHOTO-->





Almost every statement in this course is a statement about sets or functions. "The sequence converges" means a certain set of indices is eventually everything. "The function is continuous" means inverse images of small intervals contain small intervals. This section fixes the vocabulary and, just as important, shows how to *prove* things about sets and functions using nothing but their definitions.

## 1.1.0 Objectives

**You will understand**

- that two sets are equal exactly when each is a subset of the other, and that this is how set identities are proved;
- that a function *is* its set of ordered pairs, so its domain is part of the function and not an afterthought;
- why inverse images behave perfectly with unions and intersections, while direct images do not.

**You will be able to**

- prove a set identity such as a De Morgan law with a two-column proof;
- compute the direct image $f(E)$ and the inverse image $f^{-1}(H)$ for specific functions and sets;
- prove or disprove that a function is injective, surjective or bijective, and find its inverse when one exists;
- form a composite function, state its domain, and prove facts about compositions;
- represent a data table as a Python dictionary, and use it to compute images, inverse images, and an injectivity check.

## 1.1.1 Motivation: a data table is a function

The CDC WONDER Linked Birth / Infant Death database reports, for each year and for each group of mothers, the **infant mortality rate**: infant deaths per 1,000 live births {cite}`cdc_wonder_lbd`. Here are three rows of the national table, grouped by mother's single race:

| Year | Mother's single race | Deaths | Births | Rate per 1,000 |
|---|---|---|---|---|
| 2024 | Black or African American | 5,652 | 538,235 | 10.50 |
| 2024 | White | 12,362 | 2,690,057 | 4.60 |
| 2018 | Black or African American | 6,307 | 600,933 | 10.50 |

Read the table as a rule: the key *(2024, Black or African American)* goes to the number $10.50$. Three questions come up right away, and each one is a question from this section.

1. **Is the table really a function?** It is only if no key appears twice with two different rates. In a real pipeline a duplicated key is a bug, and analysts check for it.
2. **Which keys have a rate of at least 10?** That is a *filter*. In this section's language it is the **inverse image** of the set $[10,\infty)$.
3. **Does each rate identify its key?** No. The rate $10.50$ belongs to two different keys (2024 and 2018), so the rule is not **injective**.

There is a fourth, quieter point. The single-race variable starts in 2017. For 2007–2016, WONDER lists every death under "Not Available" for this variable, so the keys *(2012, White)* and *(2012, Black or African American)* are **not in the domain** of this function at all. If you change the domain, you change the function, and you change what the data can say.

## 1.1.2 Sets, elements, and equality

We use sets informally, the way working mathematicians do. A **set** is a collection of objects, called its **elements**. We write $x \in A$ when $x$ is an element of $A$, and $x \notin A$ when it is not.

```{prf:definition} Subset and equality
:label: def-subset-equal
Let $A$ and $B$ be sets.

1. $A$ is a **subset** of $B$, written $A \subseteq B$, if every element of $A$ is an element of $B$: for all $x$, $x \in A$ implies $x \in B$.
2. $A$ is a **proper subset** of $B$ if $A \subseteq B$ and some element of $B$ is not in $A$.
3. $A$ and $B$ are **equal**, written $A = B$, if they have exactly the same elements.
```

The definition gives a working rule that you will use throughout the course.

```{admonition} The two-inclusion rule
:class: important
To prove $A = B$, prove **both** $A \subseteq B$ and $B \subseteq A$. To prove $A \subseteq B$, take an *arbitrary* $x \in A$ and show that $x \in B$.
```

Sets are described either by listing their elements, such as $\{2, 4, 6\}$, or by a property, in **set-builder notation**:

$$
\{x \in S : P(x)\} = \text{the set of elements } x \text{ of } S \text{ for which } P(x) \text{ is true.}
$$

We write $:=$ for "is defined to be." These standard sets are used throughout:

$$
\N := \{1, 2, 3, \dots\}, \qquad \Z := \{0, 1, -1, 2, -2, \dots\}, \qquad \Q := \left\{ \tfrac{m}{n} : m, n \in \Z,\ n \neq 0 \right\},
$$

and $\R$, the real numbers, which Chapter 2 develops carefully. Note that in this course $0 \notin \N$.

```{prf:example} Two descriptions of one set
:label: ex-setbuilder
Let $S := \{n \in \N : n^2 - 7n + 12 = 0\}$. Factoring gives $n^2 - 7n + 12 = (n-3)(n-4)$, so the solutions are $n = 3$ and $n = 4$, and both are natural numbers. Hence $S = \{3, 4\}$.

The multiples of $5$ in $\N$ can be written $\{5k : k \in \N\}$. That is shorter than $\{n \in \N : n = 5k \text{ for some } k \in \N\}$, and it means the same thing.
```

## 1.1.3 Set operations and De Morgan's laws

```{prf:definition} Union, intersection, complement
:label: def-set-ops
Let $A$ and $B$ be sets.

1. The **union** is $A \cup B := \{x : x \in A \text{ or } x \in B\}$. Here "or" is inclusive: $x$ may be in both sets.
2. The **intersection** is $A \cap B := \{x : x \in A \text{ and } x \in B\}$.
3. The **complement of $B$ relative to $A$** (also called the set difference) is $A \setminus B := \{x : x \in A \text{ and } x \notin B\}$.

The set with no elements is the **empty set**, $\varnothing$. Two sets are **disjoint** if $A \cap B = \varnothing$.
```

Union, intersection and complement are the set versions of the words *or*, *and* and *not*. That is why the rules of logic turn into rules about sets. The most useful such rules are De Morgan's laws.

```{prf:theorem} De Morgan's laws
:label: thm-demorgan
For any sets $A$, $B$, $C$:

$$
\text{(a)}\ \ A \setminus (B \cup C) = (A \setminus B) \cap (A \setminus C), \qquad
\text{(b)}\ \ A \setminus (B \cap C) = (A \setminus B) \cup (A \setminus C).
$$
```

We prove (a) by the two-inclusion rule. Part (b) is Exercise 9.

**Proof of (a), first inclusion: $A \setminus (B \cup C) \subseteq (A \setminus B) \cap (A \setminus C)$.**

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $x \in A \setminus (B \cup C)$ be arbitrary. | Start of a subset proof |
| 2 | $x \in A$ and $x \notin B \cup C$. | Definition of $\setminus$ |
| 3 | It is not the case that ($x \in B$ or $x \in C$). | Definition of $\cup$ |
| 4 | $x \notin B$ and $x \notin C$. | "Not (P or Q)" is "(not P) and (not Q)" |
| 5 | $x \in A \setminus B$ and $x \in A \setminus C$. | Steps 2 and 4, definition of $\setminus$ |
| 6 | $x \in (A \setminus B) \cap (A \setminus C)$. | Definition of $\cap$ |

**Second inclusion: $(A \setminus B) \cap (A \setminus C) \subseteq A \setminus (B \cup C)$.**

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $x \in (A \setminus B) \cap (A \setminus C)$ be arbitrary. | Start of a subset proof |
| 2 | $x \in A \setminus B$ and $x \in A \setminus C$. | Definition of $\cap$ |
| 3 | $x \in A$, $x \notin B$, and $x \notin C$. | Definition of $\setminus$, twice |
| 4 | $x$ is in neither $B$ nor $C$, so $x \notin B \cup C$. | Definition of $\cup$ |
| 5 | $x \in A \setminus (B \cup C)$. | Steps 3 and 4, definition of $\setminus$ |

Each set is a subset of the other, so they are equal by {prf:ref}`def-subset-equal`. $\blacksquare$

**Many sets at once.** For a sequence of sets $A_1, A_2, A_3, \dots$ we define

$$
\bigcup_{n=1}^{\infty} A_n := \{x : x \in A_n \text{ for at least one } n \in \N\}, \qquad
\bigcap_{n=1}^{\infty} A_n := \{x : x \in A_n \text{ for every } n \in \N\}.
$$

```{prf:example} A shrinking family of intervals
:label: ex-nested
Let $A_n := \left(0, \tfrac{1}{n}\right) = \{x \in \R : 0 < x < \tfrac1n\}$. Then $\bigcup_{n=1}^\infty A_n = (0, 1)$, because $A_1 = (0,1)$ contains every other $A_n$.

The intersection is **empty**. Suppose some $x$ were in every $A_n$. Then $x > 0$, and $x < \tfrac1n$ for every $n$. But for $x > 0$ there is a natural number $n > \tfrac1x$ (this is the Archimedean Property, which Section 2.4 proves). For that $n$ we get $\tfrac1n < x$, so $x \notin A_n$, a contradiction. Hence $\bigcap_{n=1}^\infty A_n = \varnothing$.

Every $A_n$ is nonempty, yet no point is in all of them. Chapter 2 shows that this cannot happen for nested *closed* intervals.
```

## 1.1.4 Functions as sets of ordered pairs

```{prf:definition} Cartesian product
:label: def-cartesian
The **Cartesian product** of sets $A$ and $B$ is the set of ordered pairs $A \times B := \{(a, b) : a \in A,\ b \in B\}$.
```

For example, $\{1, 2\} \times \{x, y, z\}$ has $2 \cdot 3 = 6$ elements: $(1,x), (1,y), (1,z), (2,x), (2,y), (2,z)$. The data table of §1.1.1 has keys in the product $\text{Years} \times \text{Groups}$.

A formula such as $x^2 + 1$ is a convenient way to *describe* a function, but it is not the function. Functions can be defined in pieces, by tables, or by algorithms. The definition below covers all of these.

```{prf:definition} Function
:label: def-function
Let $A$ and $B$ be sets. A **function from $A$ to $B$** is a subset $f \subseteq A \times B$ with this property: for each $a \in A$ there is **exactly one** $b \in B$ with $(a, b) \in f$. We write $f : A \to B$ and $b = f(a)$.

- $A$ is the **domain** of $f$, written $D(f)$.
- The set of second entries, $R(f) := \{f(a) : a \in A\}$, is the **range** of $f$. Always $R(f) \subseteq B$, and the two may differ.
```

"Exactly one" contains two requirements. **Existence**: every $a \in A$ has a partner. **Uniqueness**: if $(a, b) \in f$ and $(a, b') \in f$, then $b = b'$. For subsets of the plane, uniqueness is the familiar *vertical line test*.

```{prf:example} Which relations are functions?
:label: ex-is-function
Let $A := \{1, 2, 3\}$ and $B := \{p, q\}$.

1. $\{(1,p), (2,q), (3,p)\}$ is a function from $A$ to $B$, with range $\{p, q\} = B$.
2. $\{(1,p), (2,q)\}$ is **not** a function from $A$ to $B$. Existence fails at $3$. It *is* a function from $\{1,2\}$ to $B$, which shows that the domain is part of the definition.
3. $\{(1,p), (1,q), (2,p), (3,q)\}$ is **not** a function. Uniqueness fails at $1$.
4. The unit circle $\{(x, y) \in \R^2 : x^2 + y^2 = 1\}$ is not the graph of a function of $x$ on $[-1, 1]$, because $(0, 1)$ and $(0, -1)$ both lie on it.
```

## 1.1.5 Direct and inverse images

```{prf:definition} Direct image and inverse image
:label: def-images
Let $f : A \to B$.

1. For $E \subseteq A$, the **direct image** of $E$ is $f(E) := \{f(x) : x \in E\} \subseteq B$.
2. For $H \subseteq B$, the **inverse image** of $H$ is $f^{-1}(H) := \{x \in A : f(x) \in H\} \subseteq A$.
```

The notation $f^{-1}(H)$ makes sense for *every* function, including functions with no inverse. It names the set of inputs that land in $H$. In data work this is a **filter**: "all rows whose value lies in $H$."

```{prf:example} Images under squaring
:label: ex-images-square
Let $f : \R \to \R$, $f(x) := x^2$.

1. The direct image of $E := [-1, 3]$ is $f(E) = [0, 9]$. Every value $x^2$ with $-1 \le x \le 3$ lies in $[0, 9]$, and each $y \in [0, 9]$ equals $f(\sqrt{y})$ with $\sqrt{y} \in [0, 3] \subseteq E$.
2. The inverse image of $H := [1, 4]$ is $f^{-1}(H) = \{x : 1 \le x^2 \le 4\} = [-2, -1] \cup [1, 2]$.
3. $f^{-1}(f(E)) = f^{-1}([0, 9]) = [-3, 3]$, which is strictly larger than $E = [-1, 3]$. Going forward and then back can pick up extra points when $f$ is not injective.
4. $f^{-1}([-5, -1]) = \varnothing$, since no square is negative.
```

Inverse images respect every set operation. This is the main reason topology and continuity are phrased in terms of inverse images (Chapter 5).

```{prf:theorem} Inverse images preserve unions and intersections
:label: thm-preimage
Let $f : A \to B$ and $G, H \subseteq B$. Then

$$
f^{-1}(G \cup H) = f^{-1}(G) \cup f^{-1}(H) \qquad \text{and} \qquad f^{-1}(G \cap H) = f^{-1}(G) \cap f^{-1}(H).
$$
```

**Proof of the intersection identity.** Here each step is an "if and only if," so a single chain proves both inclusions at once.

| Step | Statement | Reason |
|---|---|---|
| 1 | $x \in f^{-1}(G \cap H)$ | Starting point |
| 2 | $\iff f(x) \in G \cap H$ | Definition of inverse image |
| 3 | $\iff f(x) \in G$ and $f(x) \in H$ | Definition of $\cap$ |
| 4 | $\iff x \in f^{-1}(G)$ and $x \in f^{-1}(H)$ | Definition of inverse image, twice |
| 5 | $\iff x \in f^{-1}(G) \cap f^{-1}(H)$ | Definition of $\cap$ |

Since $x$ belongs to the left side exactly when it belongs to the right side, the sets are equal. The union identity is the same argument with "or" in place of "and" (Exercise 10). $\blacksquare$

Direct images are not as well behaved.

```{prf:theorem} Direct images and intersections
:label: thm-image-intersection
Let $f : A \to B$ and $E, F \subseteq A$. Then $f(E \cap F) \subseteq f(E) \cap f(F)$, and equality can fail.
```

*Proof.* Let $y \in f(E \cap F)$. Then $y = f(x)$ for some $x \in E \cap F$. Since $x \in E$, we have $y \in f(E)$. Since $x \in F$, we have $y \in f(F)$. Hence $y \in f(E) \cap f(F)$.

For failure, take $f(x) = x^2$, $E = [-1, 0]$ and $F = [0, 1]$. Then $E \cap F = \{0\}$, so $f(E \cap F) = \{0\}$. But $f(E) = f(F) = [0, 1]$, so $f(E) \cap f(F) = [0, 1] \neq \{0\}$. $\blacksquare$

The reverse inclusion fails because a point $y \in f(E) \cap f(F)$ may come from one point of $E$ and a *different* point of $F$. Here $y = 1$ comes from $-1 \in E$ and from $1 \in F$.

## 1.1.6 Injective, surjective, and bijective functions

```{prf:definition} Injective, surjective, bijective
:label: def-jections
Let $f : A \to B$.

1. $f$ is **injective** (one-to-one) if different inputs give different outputs. Equivalently, for all $x_1, x_2 \in A$, $f(x_1) = f(x_2)$ implies $x_1 = x_2$.
2. $f$ is **surjective** (onto $B$) if $f(A) = B$. That is, every $b \in B$ equals $f(a)$ for at least one $a \in A$.
3. $f$ is **bijective** if it is both injective and surjective.
```

```{admonition} How to prove each property
:class: important
- **Injective.** Assume $f(x_1) = f(x_2)$ and deduce $x_1 = x_2$.
- **Not injective.** Exhibit specific $x_1 \neq x_2$ with $f(x_1) = f(x_2)$.
- **Surjective.** Take an arbitrary $b \in B$, find an $a$ (usually by solving $f(a) = b$), and *check* that $a \in A$.
- **Not surjective.** Exhibit one specific $b \in B$ that is never hit.
```

Whether a function is surjective depends on the target set $B$, and whether it is injective depends on the domain $A$. The squaring rule shows this:

| Function | Injective? | Surjective? |
|---|---|---|
| $x \mapsto x^2$, from $\R$ to $\R$ | No: $f(-2) = f(2)$ | No: $-1$ is never hit |
| $x \mapsto x^2$, from $\R$ to $[0, \infty)$ | No | Yes |
| $x \mapsto x^2$, from $[0, \infty)$ to $[0, \infty)$ | Yes | Yes: a bijection |

```{prf:example} A rational function that is a bijection
:label: ex-bijection-rational
Let $A := \R \setminus \{2\}$ and $f(x) := \dfrac{3x + 1}{x - 2}$ for $x \in A$.

*Injective.* Suppose $f(x_1) = f(x_2)$. Cross-multiplying gives $(3x_1 + 1)(x_2 - 2) = (3x_2 + 1)(x_1 - 2)$. Expanding,

$$
3x_1x_2 - 6x_1 + x_2 - 2 = 3x_1x_2 - 6x_2 + x_1 - 2,
$$

which simplifies to $-7x_1 = -7x_2$, so $x_1 = x_2$.

*Range.* Solve $y = \frac{3x+1}{x-2}$ for $x$: $y(x - 2) = 3x + 1$ gives $x(y - 3) = 2y + 1$, so $x = \frac{2y + 1}{y - 3}$. This works exactly when $y \neq 3$. We must also check that this $x$ is in $A$. If $\frac{2y+1}{y-3} = 2$, then $2y + 1 = 2y - 6$, which is impossible. So $x \neq 2$. Hence $R(f) = \R \setminus \{3\}$, and $f$ is a bijection of $\R \setminus \{2\}$ onto $\R \setminus \{3\}$.
```

```{prf:definition} Inverse function
:label: def-inverse
If $f : A \to B$ is a bijection, its **inverse function** is $f^{-1} := \{(b, a) \in B \times A : (a, b) \in f\}$. It is a function from $B$ to $A$, and $b = f(a)$ if and only if $a = f^{-1}(b)$.
```

Swapping the pairs of a non-bijection does not give a function. If $f$ is not injective, some $b$ would have two partners. If $f$ is not surjective, some $b$ would have none. In {prf:ref}`ex-bijection-rational`, $f^{-1}(y) = \frac{2y+1}{y-3}$ for $y \neq 3$. When $f$ is a bijection, the inverse image $f^{-1}(H)$ is the same set as the direct image of $H$ under the inverse function, so the two meanings of the symbol agree.

## 1.1.7 Composition and restriction

```{prf:definition} Composition
:label: def-composition
Let $f : A \to B$ and $g : B \to C$. The **composite** $g \circ f : A \to C$ is defined by $(g \circ f)(x) := g(f(x))$. Note the order: $f$ acts first.
```

If $g$ is only defined on part of $B$, then $g \circ f$ is defined only for those $x$ with $f(x) \in D(g)$.

```{prf:example} Order matters, and so do domains
:label: ex-composition
1. Let $f(x) := x + 1$ and $g(x) := x^2$ on $\R$. Then $(g \circ f)(x) = (x + 1)^2 = x^2 + 2x + 1$, while $(f \circ g)(x) = x^2 + 1$. These differ at $x = 1$ ($4$ versus $2$), so $g \circ f \neq f \circ g$.
2. Let $f(x) := 4 - x^2$ on $\R$ and $g(y) := \sqrt{y}$ on $[0, \infty)$. The formula $\sqrt{4 - x^2}$ is meaningful only when $4 - x^2 \ge 0$, so the domain of $g \circ f$ is $f^{-1}([0, \infty)) = [-2, 2]$.
```

```{prf:theorem} Compositions of injections and surjections
:label: thm-compose-jections
Let $f : A \to B$ and $g : B \to C$.

1. If $f$ and $g$ are injective, then $g \circ f$ is injective.
2. If $f$ and $g$ are surjective, then $g \circ f$ is surjective.

Hence a composite of bijections is a bijection.
```

**Proof of 1.**

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $x_1, x_2 \in A$ with $(g \circ f)(x_1) = (g \circ f)(x_2)$. | Assumption to test injectivity |
| 2 | $g(f(x_1)) = g(f(x_2))$. | Definition of $\circ$ |
| 3 | $f(x_1) = f(x_2)$. | $g$ is injective; apply it to the points $f(x_1), f(x_2) \in B$ |
| 4 | $x_1 = x_2$. | $f$ is injective |
| 5 | $g \circ f$ is injective. | Steps 1–4 and {prf:ref}`def-jections` |

**Proof of 2.**

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $c \in C$ be arbitrary. | Start of a surjectivity proof |
| 2 | There is $b \in B$ with $g(b) = c$. | $g$ is surjective |
| 3 | There is $a \in A$ with $f(a) = b$. | $f$ is surjective |
| 4 | $(g \circ f)(a) = g(f(a)) = g(b) = c$. | Definition of $\circ$; Steps 2–3 |
| 5 | $g \circ f$ is surjective. | $c$ was arbitrary |

$\blacksquare$

The theorem also has a converse half, about what you can conclude *from* $g \circ f$. That half is Exercise 13, and only one of its two natural guesses is true.

```{prf:definition} Restriction
:label: def-restriction
If $f : A \to B$ and $A_1 \subseteq A$, the **restriction** of $f$ to $A_1$ is the function $f|_{A_1} : A_1 \to B$ given by $f|_{A_1}(x) := f(x)$.
```

Restriction lets a function have an inverse after all. Squaring on $\R$ is not injective, but its restriction to $[0, \infty)$ is a bijection onto $[0, \infty)$, and its inverse is the square-root function. The inverse trigonometric functions are made the same way. Sine, for example, is restricted to $[-\pi/2, \pi/2]$.

## 1.1.8 Worked example: proving a statement from definitions

```{prf:example} Inverse image of a composition
:label: ex-preimage-composition
**Claim.** If $f : A \to B$, $g : B \to C$ and $H \subseteq C$, then $(g \circ f)^{-1}(H) = f^{-1}\big(g^{-1}(H)\big)$.

*Proof.* For $x \in A$:

$$
x \in (g \circ f)^{-1}(H) \iff g(f(x)) \in H \iff f(x) \in g^{-1}(H) \iff x \in f^{-1}\big(g^{-1}(H)\big).
$$

Each step unpacks the definition of an inverse image. Notice the reversal: on the left $f$ acts first, but on the right we undo $g$ first. Filtering a two-stage pipeline works the same way. To find the raw inputs whose final output lies in $H$, first find which intermediate values pass, then which inputs produce those values. $\blacksquare$
```

## 1.1.9 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Proving only one inclusion.** Showing $A \subseteq B$ does not show $A = B$. A set-equality proof needs both directions, or a chain in which every step is an "if and only if."

**Checking examples instead of an arbitrary element.** "It works for $x = 1$ and $x = 2$" proves nothing about all $x$. Start with "let $x$ be arbitrary" and use only definitions.

**Treating $f^{-1}(H)$ as needing an inverse function.** The inverse image is defined for every function. Only the inverse *function* requires a bijection.

**Assuming $f(E \cap F) = f(E) \cap f(F)$.** Only "$\subseteq$" holds in general ({prf:ref}`thm-image-intersection`).

**Forgetting the domain or the target.** "Is $x \mapsto x^2$ surjective?" has no answer until the target set is named. "Is it injective?" has no answer until the domain is named.

**Reading $g \circ f$ left to right.** In $g \circ f$, the function $f$ acts first.
```

## 1.1.10 Quick Check

1. Let $A := \{1, 2, 3, 4\}$ and $B := \{3, 4, 5\}$. List $A \cup B$, $A \cap B$, $A \setminus B$ and $B \setminus A$.
2. True or false: $\varnothing \subseteq A$ for every set $A$.
3. For $f(x) := |x|$ on $\R$, find $f^{-1}(\{3\})$ and $f([-2, 1])$.
4. Is $f : \N \to \N$, $f(n) := n + 1$, injective? Is it surjective?

````{admonition} Answers to Quick Checks
:class: dropdown
1. $A \cup B = \{1,2,3,4,5\}$, $A \cap B = \{3,4\}$, $A \setminus B = \{1,2\}$, $B \setminus A = \{5\}$.
2. True. The statement "every element of $\varnothing$ is in $A$" has no element that could make it false. (Statements of this kind are called *vacuously true*.)
3. $f^{-1}(\{3\}) = \{-3, 3\}$ and $f([-2,1]) = [0, 2]$.
4. Injective: $n + 1 = m + 1$ gives $n = m$. Not surjective: $1 \in \N$ is not $n + 1$ for any $n \in \N$, because $0 \notin \N$.
````

## 1.1.11 Now do it in Python

The dataset `data/cdc_wonder_infant_mortality_2007_2024.xlsx` was downloaded from CDC WONDER on 14 December 2026 {cite}`cdc_wonder_lbd`. It holds **national** infant deaths, live births, and the rate per 1,000 live births, grouped by year and by a mother's-race variable. (The WONDER web service returns only national totals for these vital statistics. State and county tables must be exported by hand from the web form.) Sheet `single_race` uses the six single-race groups that start in 2017. Sheet `bridged_race_hispanic` uses the older bridged-race/Hispanic-origin groups.

The code below builds the table as a Python dictionary. A dictionary is literally a set of key–value pairs with unique keys, which is {prf:ref}`def-function` in code.

```python
from collections import Counter
import pandas as pd

df = pd.read_excel("data/cdc_wonder_infant_mortality_2007_2024.xlsx",
                   sheet_name="single_race")
df = df[df["MotherSingleRace"] != "Not Available"]      # keep years where the variable exists

# 1. The table as a set of ordered pairs (key, rate)
f = {(int(r.Year), r.MotherSingleRace): float(r.RatePer1000)
     for r in df.itertuples()}
print("Rows in table:", len(df), "| keys in f:", len(f))   # equal => no key repeats

# 2. Domain and range
domain = set(f)
rng = set(f.values())
print("|D(f)| =", len(domain), "| |R(f)| =", len(rng))

# 3. Set operations on subsets of the domain
High = {k for k in domain if f[k] > 8}                 # rate above 8 per 1,000
Black = {k for k in domain if k[1] == "Black or African American"}
print("|High| =", len(High), "| |Black| =", len(Black))
print("|High ∩ Black| =", len(High & Black), "| |High \\ Black| =", len(High - Black))
print("High \\ Black =", sorted(High - Black))

# 4. Direct image and inverse image
def image(func, E):
    return {func[x] for x in E}

def preimage(func, H):
    return {x for x in func if func[x] in H}

E2024 = {k for k in domain if k[0] == 2024}
img = image(f, E2024)
print("f(E2024): min =", min(img), "max =", max(img))
H = {v for v in rng if v >= 10}                           # H = R(f) ∩ [10, ∞)
print("f^-1([10, inf)) =", sorted(preimage(f, H)))

# 5. Is f injective?
repeats = {v: [k for k in domain if f[k] == v] for v, c in Counter(f.values()).items() if c > 1}
print("Repeated values:", repeats)

# 6. The projection p(year, race) = year
years = {k[0] for k in domain}
print("p is surjective onto", min(years), "-", max(years), ":", years == set(range(2017, 2025)))
print("p injective?", len(domain) == len(years))

# 7. A shifting domain: the bridged-race variable
b = pd.read_excel("data/cdc_wonder_infant_mortality_2007_2024.xlsx",
                  sheet_name="bridged_race_hispanic")
cats = lambda y: set(b.loc[b["Year"] == y, "MotherBridgedRaceHispanicOrigin"])
print("Categories in 2016 but not 2024:", sorted(cats(2016) - cats(2024)))
print("Categories in 2024 but not 2016:", sorted(cats(2024) - cats(2016)))

# 8. Ratio of Black to White rates by year
for y in sorted(years):
    print(y, round(f[(y, "Black or African American")] / f[(y, "White")], 2))
```

Output:

```text
Rows in table: 48 | keys in f: 48
|D(f)| = 48 | |R(f)| = 45
|High| = 13 | |Black| = 8
|High ∩ Black| = 8 | |High \ Black| = 5
High \ Black = [(2017, 'American Indian or Alaska Native'), (2018, 'Native Hawaiian or Other Pacific Islander'), (2022, 'American Indian or Alaska Native'), (2023, 'American Indian or Alaska Native'), (2024, 'American Indian or Alaska Native')]
f(E2024): min = 3.95 max = 10.5
f^-1([10, inf)) = [(2017, 'Black or African American'), (2018, 'Black or African American'), (2019, 'Black or African American'), (2020, 'Black or African American'), (2021, 'Black or African American'), (2022, 'Black or African American'), (2023, 'Black or African American'), (2024, 'Black or African American')]
Repeated values: {6.8: [(2017, 'More than one race'), (2018, 'More than one race')], 10.5: [(2024, 'Black or African American'), (2018, 'Black or African American')], 4.66: [(2019, 'White'), (2022, 'White')]}
p is surjective onto 2017 - 2024 : True
p injective? False
Categories in 2016 but not 2024: ['Non-Hispanic Black', 'Non-Hispanic White']
Categories in 2024 but not 2016: []
2017 2.18
2018 2.22
2019 2.24
2020 2.23
2021 2.24
2022 2.24
2023 2.25
2024 2.28
```

**Reading the output with this section's definitions.**

- *It is a function.* There are 48 rows and 48 distinct keys, so no key has two rates. The domain is $\{2017, \dots, 2024\} \times \{6 \text{ groups}\}$, which has $8 \times 6 = 48$ elements.
- *It is not injective.* The range has only 45 elements for 48 keys. The output names the three collisions, including $f(2018, \text{Black}) = f(2024, \text{Black}) = 10.50$. A rate alone cannot tell you which year and group it came from.
- *Inverse image as a filter.* $f^{-1}([10, \infty))$ is exactly the eight Black-mother keys, one for every year from 2017 to 2024. No other group reached 10 deaths per 1,000 in any year.
- *Set operations.* $\text{Black} \subseteq \text{High}$, because $\text{High} \cap \text{Black} = \text{Black}$. The five keys in $\text{High} \setminus \text{Black}$ come from the two smallest groups, American Indian or Alaska Native and Native Hawaiian or Other Pacific Islander.
- *Projection.* $p(\text{year}, \text{group}) = \text{year}$ is surjective onto $\{2017, \dots, 2024\}$ but not injective. Six keys share each year.
- *The domain moved.* The categories "Non-Hispanic Black" and "Non-Hispanic White" have rows for 2016 and none for 2024. CDC's documentation states that bridged-race groups exist only for infant deaths in 2007–2019, and single-race groups only from 2017 on {cite}`cdc_wonder_lbd`.

```{figure} figures/s1_1_rates_by_race.png
:name: fig-s1-1-rates
:alt: Line chart of U.S. infant mortality rate per 1,000 live births by mother's single race, 2017 to 2024. Black or African American is highest, near 10 to 10.5. American Indian or Alaska Native and Native Hawaiian or Other Pacific Islander are between about 6.6 and 8.6. More than one race is about 6.1 to 6.8. White is about 4.5 to 4.8. Asian is lowest, about 3.4 to 4.0.

Infant mortality rate by mother's single race, 2017–2024 (CDC WONDER, national data). Each point is one value $f(\text{year}, \text{group})$. The Black rate is about 2.2 to 2.3 times the White rate in every year shown.
```

```{admonition} Data Science Connection
:class: tip
**Joins, filters and keys are set theory.** A filter is an inverse image. `df[col].unique()` is a direct image. Checking that a key column has no duplicates checks the uniqueness half of "is a function." An inner join keeps the intersection of two key sets.

**Domains carry decisions.** When a reporting system changes its race categories, the domain of the function changes. The 2016 and 2024 tables above are *different functions*, and no formula converts one into the other without assumptions. CDC notes that the single-race and bridged-race groups are not fully comparable, partly because of the new "More than one race" group {cite}`cdc_wonder_lbd`. Who appears in the domain, and under which label, decides which disparities a dataset can show. Across 2017–2024 the infant mortality rate for babies of Black mothers was 2.18 to 2.28 times the rate for babies of White mothers. That gap is visible only because the domain keeps those groups separate. This is the *Data Curation* and *Ethics* side of the AUC Data Science and Analytics Framework {cite}`auc_dsa_framework`.
```

```{admonition} Looking Ahead
:class: seealso
Section 1.2 builds the proof technique for statements about every $n \in \N$, which is mathematical induction. Section 1.3 uses bijections to count. Two sets have the same size exactly when there is a bijection between them, and that idea leads to the surprising fact that $\N$ and $\Q$ are the same size.
```

## 1.1.12 Exercises

### Quick Check

1. Let $A := \{n \in \N : n \le 30\}$, $B := \{4k - 1 : k \in \N\}$ and $C := \{3k : k \in \N\}$. List $A \cap B \cap C$ and $(A \cap B) \setminus C$.
2. Describe $\{x \in \R : x^2 < 9\} \setminus \{x \in \R : x \ge 0\}$ as an interval.

````{admonition} Answers
:class: dropdown
1. $A \cap B = \{3, 7, 11, 15, 19, 23, 27\}$. Of these, the multiples of $3$ are $3, 15, 27$, so $A \cap B \cap C = \{3, 15, 27\}$ and $(A \cap B) \setminus C = \{7, 11, 19, 23\}$.
2. $(-3, 3) \setminus [0, \infty) = (-3, 0)$.
````

### Basic Practice

3. Prove that $A \subseteq B$ if and only if $A \cup B = B$. *(Hint: two implications. For "$\Leftarrow$", take $x \in A$ and note $x \in A \cup B$.)*
4. Let $f(x) := \dfrac{1}{1 + x^2}$ on $\R$. Find (a) $f([0, 2])$ and (b) $f^{-1}\left(\left[\tfrac12, 1\right]\right)$.
5. Decide whether each function is injective, surjective, both, or neither. Justify each answer. (a) $f : \Z \to \Z$, $f(n) := 2n$. (b) $g : \R \to \R$, $g(x) := x^3$. (c) $h : \R \to [0, \infty)$, $h(x) := |x|$.
6. For $f(x) := 2x - 1$ and $g(x) := x^2 + 3$ on $\R$, compute $g \circ f$ and $f \circ g$, and find a point where they differ.

````{admonition} Solution to Exercise 4
:class: dropdown
(a) On $[0, 2]$, $1 + x^2$ increases from $1$ to $5$, so $f$ decreases from $1$ to $\tfrac15$, taking every value in between. Hence $f([0,2]) = \left[\tfrac15, 1\right]$.

(b) We need $\tfrac12 \le \frac{1}{1+x^2} \le 1$. The right inequality always holds. The left one is $1 + x^2 \le 2$, that is, $x^2 \le 1$. So $f^{-1}\left(\left[\tfrac12, 1\right]\right) = [-1, 1]$.
````

````{admonition} Solution to Exercise 5
:class: dropdown
(a) Injective: $2n = 2m$ gives $n = m$. Not surjective: $1$ is odd, so it is never $2n$. (b) Bijective: $x_1^3 = x_2^3$ gives $x_1 = x_2$ (cube roots are unique in $\R$), and every $y$ equals $g(\sqrt[3]{y})$. (c) Surjective, since $y \ge 0$ equals $h(y)$. Not injective, since $h(-1) = h(1)$.
````

### Intermediate Practice

7. Show that $g(x) := \dfrac{x}{1 + |x|}$ is a bijection of $\R$ onto $(-1, 1)$, and that its inverse is $g^{-1}(y) = \dfrac{y}{1 - |y|}$. *(Hint: treat $x \ge 0$ and $x < 0$ separately, and note that $g(x)$ has the same sign as $x$.)*
8. Let $f : A \to B$ and $E, F \subseteq A$. Prove that $f(E \cup F) = f(E) \cup f(F)$.
9. Prove De Morgan's law (b), $A \setminus (B \cap C) = (A \setminus B) \cup (A \setminus C)$, as a two-column proof.
10. Complete the proof of {prf:ref}`thm-preimage` by proving $f^{-1}(G \cup H) = f^{-1}(G) \cup f^{-1}(H)$.

### Valid or invalid argument?

11. A student writes: *"Claim: $f(E \cap F) = f(E) \cap f(F)$. Proof: let $y \in f(E) \cap f(F)$. Then $y = f(x)$ with $x \in E$, and $y = f(x)$ with $x \in F$. So $x \in E \cap F$ and $y \in f(E \cap F)$."* Is the argument valid? If not, name the exact faulty step.

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** The second "$y = f(x)$" reuses the letter $x$. From $y \in f(E)$ we get *some* $x_1 \in E$ with $f(x_1) = y$, and from $y \in f(F)$ we get *some* $x_2 \in F$ with $f(x_2) = y$. Nothing forces $x_1 = x_2$. The counterexample in {prf:ref}`thm-image-intersection` has $x_1 = -1$ and $x_2 = 1$. (If $f$ is injective, then $x_1 = x_2$ and the argument becomes correct.)
````

### Counterexample hunt

12. For each false statement, find a function and sets that break it. (a) $f^{-1}(f(E)) = E$ for every $E \subseteq A$. (b) $f(f^{-1}(H)) = H$ for every $H \subseteq B$. Then say which extra hypothesis on $f$ repairs each one.

````{admonition} Hints and answers
:class: dropdown
(a) {prf:ref}`ex-images-square` already gives one: $f(x) = x^2$, $E = [-1, 3]$, and $f^{-1}(f(E)) = [-3, 3]$. *Injectivity* repairs it. (b) Take $f(x) = x^2$ and $H = [-1, 1]$. Then $f^{-1}(H) = [-1, 1]$ and $f(f^{-1}(H)) = [0, 1] \neq H$. *Surjectivity* repairs it.
````

### Is it true?

13. Let $f : A \to B$ and $g : B \to C$. Decide which of these are true, and prove or disprove each. (a) If $g \circ f$ is injective, then $f$ is injective. (b) If $g \circ f$ is injective, then $g$ is injective. (c) If $g \circ f$ is surjective, then $g$ is surjective.

````{admonition} Solution to Exercise 13
:class: dropdown
(a) **True.** If $f(x_1) = f(x_2)$, apply $g$ to get $(g \circ f)(x_1) = (g \circ f)(x_2)$. Injectivity of $g \circ f$ then gives $x_1 = x_2$.

(b) **False.** Let $A = \{0\}$, $B = \{0, 1\}$, $C = \{0\}$, $f(0) = 0$, and let $g$ send both points to $0$. Then $g \circ f$ is injective, because its domain has one point, but $g$ is not.

(c) **True.** Each $c \in C$ equals $g(f(a))$ for some $a$, so $c = g(b)$ with $b = f(a) \in B$.
````

### Python Practice

14. Using the `single_race` sheet, build the function $r$ that sends each key to its **births** instead of its rate. Is $r$ injective on the 48 keys? Print any repeated values. *(Births are large counts, so repeats are much less likely than for rates. Explain why in one sentence.)*
15. Using the `bridged_race_hispanic` sheet, compute the set of categories present in each year from 2007 to 2024, and print the years in which this set changes. Connect your answer to the phrase "the domain of the function changed."

### Challenge

16. Let $f : A \to B$. Prove that $f$ is injective if and only if $f(E \cap F) = f(E) \cap f(F)$ for **all** subsets $E, F \subseteq A$.
17. Suppose $f : A \to B$ and $g : B \to A$ satisfy $g(f(a)) = a$ for every $a \in A$, and $f(g(b)) = b$ for every $b \in B$. Prove that $f$ is a bijection and $g = f^{-1}$.

````{admonition} Hint for Exercise 16
:class: dropdown
"$\Rightarrow$": you already have "$\subseteq$". For "$\supseteq$", use injectivity to show the two preimage points found in Exercise 11 are equal. "$\Leftarrow$": if $f(x_1) = f(x_2)$, apply the identity to $E = \{x_1\}$ and $F = \{x_2\}$. If $x_1 \neq x_2$, the left side is $f(\varnothing) = \varnothing$, but the right side contains $f(x_1)$.
````

## 1.1.13 Say it out loud

```{admonition} Say it out loud
:class: note
In two minutes, explain to a classmate *without symbols* why "filter the rows whose value is in $H$" is the same as computing $f^{-1}(H)$, and why that filter is defined even when the table's values repeat. Then explain, using the CDC example, what it means for a reclassification of race categories to "change the domain of the function." Your listener should be able to say back to you what an inverse image is.
```

## 1.1.14 Summary

Two sets are equal when each is a subset of the other. Set identities, such as De Morgan's laws, are proved by taking an arbitrary element and applying definitions step by step. A function $f : A \to B$ is a set of ordered pairs in which each element of the domain $A$ appears exactly once as a first entry. The domain is part of the function. The inverse image $f^{-1}(H)$ exists for every function and preserves unions and intersections. The direct image preserves unions, but for intersections only "$\subseteq$" holds unless $f$ is injective. Injective means equal outputs force equal inputs. Surjective means every target element is hit. A bijection has an inverse function obtained by swapping pairs. Composition runs right to left, preserves injectivity and surjectivity, and inverts by reversing the order, $(g \circ f)^{-1}(H) = f^{-1}(g^{-1}(H))$. Restriction can make a non-injective function invertible. In data terms, a keyed table is a function, a filter is an inverse image, the distinct values form a direct image, and a change in categories changes the domain.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §1.1, "Sets and Functions," pp. 1–12 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §1.2, "Sets and Functions," pp. 5–10 {cite}`davidson_donsig_2002`.
