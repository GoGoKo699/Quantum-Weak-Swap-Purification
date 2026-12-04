# The signal threshold for expected copy cost

One retained qudit meets one raw qudit at each filtering step. On acceptance the filter keeps the retained qudit. On rejection it discards both qudits and restarts with a raw copy. The signal weight $`s`$ and dimension $`d`$ are fixed and known. Let $`p=s+(1-s)/d`$ be the raw target population, and put $`b=1-p`$. Define $`V(\epsilon)`$ as the infimum of the expected number of raw copies over all choices of filter strength, including policies that adapt across attempts. Every returned state must meet target infidelity $`\epsilon`$. Storage and the filter are ideal. [Full model](model.md) · [Weak-SWAP instrument](weak-swap.md)

## Optimal cost

| Signal | Asymptotics as the target infidelity tends to zero |
| --- | --- |
| $`s\gt b`$ | $`V(\epsilon)\sim b\epsilon^{-1}/(s-b)^2`$ |
| $`s=b`$ | $`V(\epsilon)\sim \epsilon^{-1}\log^2(1/\epsilon)/(4s)`$ |
| $`s\lt b`$ | $`\epsilon^{b/s} V(\epsilon)`$ tends to a finite, strictly positive constant. |

The critical input weight is $`s=(d-1)/(2d-1)`$, which is $`1/3`$ for a qubit. Below this weight the restart penalty changes the power of the target infidelity. At the critical weight it adds a squared logarithm. These are fixed-dimension, fixed-signal asymptotics for this instrument with discard on rejection. A receiver that recovers a state on rejection or applies different joint operations has a different allowed set of protocols.

## Schedules

Write $`r`$ for the held target population, $`e=1-r`$ for its infidelity, and define

```math
X=2rs e,\qquad g(r)=\frac{X}{X+r-p}.
```

For $`s\gt b`$, the [inverse-infidelity schedule](sample-cost.md#schedule-and-accepted-trajectory) uses $`u=(s-b)g(r)/(2s)`$. For $`s=b`$, choose any fixed $`L\gt 0`$ and use

```math
u=\min\left\{\frac{2e}{L+\log(b/e)},\frac{g(r)}{2}\right\}.
```

For $`s\lt b`$, choose any $`k\gt 0`$ and $`0\lt\delta\lt b/s-1`$, and use

```math
u=\min\left\{ k e^{1+\delta},\frac{g(r)}{2}\right\}.
```

All schedules begin at $`e=b`$. The cap guarantees a positive accepted gain and limits the strength to one half. In the last two schedules the cap is inactive for sufficiently small $`e`$. The held population can be computed from the number of consecutive successes and the exact transition. After a rejection reset that count and charge a new seed. [Finite recurrence checks](../verification/README.md)

## Reduce adaptive policies to paths

For a step of strength $`u`$, let $`D`$ be the acceptance probability and $`e'`$ the infidelity on acceptance. The exact transition gives

```math
D=1-2u(1-u)(b+se),\qquad e-e'=\frac{u\left[2rs e(1-u)-u(r-p)\right]}{D}.
```

For a fixed strength the acceptance probability and the accepted population are nondecreasing in $`r`$. For the latter, write $`q=(1-s)/d`$, $`A=(1-u)^2+2u(1-u)p`$, and $`D_0=(1-u)^2+u^2+2u(1-u)q`$. The accepted population is $`(Ar+u^2p)/(D_0+2u(1-u)sr)`$. Its derivative has numerator

```math
(1-u)^2 D_0+2u(1-u)p(D_0-u^2s)\ge 0.
```

An attempt ends when it rejects, abandons the held state, or returns an output. Given the prior history and classical random choices, its sequence of strengths along the all-accepted branch is a fixed path. For a path that returns a qualifying output, the ratio of expected copies in a single attempt to the probability of finishing that path is $`W_m`$, where $`m`$ is the path length and

```math
W_0=1,\qquad W_{j+1}=\frac{W_j+1}{D_j}.
```

The ratio includes the seed and the fresh copy consumed by any failed round. Removing a nonimproving step leaves the held population at least as high at every later step and increases each later acceptance probability or leaves it unchanged. The recurrence therefore never charges more for the shorter path. Stop on the first target crossing. To compare all policies, apply the fixed-path lower bound to each attempt cost divided by its success probability, conditional on the history and random choices. Attempts without success contribute only cost. Summing the resulting cost inequalities over all attempts gives the same lower bound for any policy that returns almost surely. Repeating any fixed path attains its recurrence cost, so the infimum is the same over strictly improving paths and over adaptive policies.

## Small-error comparison

Put $`a=2s`$ and $`x=u/e`$. A positive gain at sufficiently small $`e`$ requires bounded $`x`$. Let $`t=\log(e_{\mathrm{in}}/e)`$, where $`e_{\mathrm{in}}`$ is the first error in a fixed small-error region. From the exact transition, uniformly over improving strengths,

```math
\Delta t=[a-bx+O(e)]u,\qquad -\log D=[2b+O(e)]u.
```

For any fixed $`\gamma\gt 0`$, scale the expected copy count by defining $`Z=e^\gamma W`$ and $`H_\gamma=(e'/e)^\gamma/D`$. Then

```math
Z'=H_\gamma Z+e'^\gamma/D,\qquad \log H_\gamma=[2b-\gamma a+\gamma bx+O(e)]u.
```

Improving stages move the error by at most a constant times $`e^2`$. Thus the first error at or below a small fixed cutoff $`e_*`$ is in $`[e_*/2,e_*]`$ by monotonicity of the accepted population. The same bound gives $`e'/\epsilon\to 1`$ uniformly at the first crossing of a target $`\epsilon`$. The cumulative sum of stage errors in the region diverges uniformly as $`\epsilon`$ tends to zero, since $`\Delta t=O(e)`$ and $`t`$ diverges.

### Above the threshold

Use $`\gamma=1`$. The leading term of $`H_1-1`$ is $`e[(2b-a)x+bx^2]`$, and the additive term is $`e[1+O(e)]`$. The quadratic has minimum $`-(s-b)^2/b`$. Fix any $`c\lt b/(s-b)^2`$. At sufficiently small $`e`$, when $`Z\lt c`$ the recurrence increases $`Z`$ by at least a positive constant times $`e`$. If $`H_1\lt 1`$, this follows by replacing $`Z`$ by $`c`$ in the term $`(H_1-1)Z`$. If $`H_1\ge 1`$, the additive term alone gives the increase. Once $`Z\ge c`$, the next stage stays above $`c`$ by comparing its recurrence to that of a value starting at $`c`$. Divergence of the stage-error sum forces $`Z\ge c`$ for sufficiently small targets. Taking $`c`$ to the limiting coefficient gives the converse. The [existing schedule](sample-cost.md#count-the-failures) attains that coefficient.

### At the threshold

Here $`2b=a`$. With $`\gamma=1`$, compare the recurrence to the lower bound $`Z\ge cT^2`$, where $`T=\max(t-M,0)`$ for a large fixed $`M`$. For $`t\ge M`$ the uniform expansions imply

```math
\frac{(T+\Delta t)^2-H_1T^2}{e}\le 2a(Tx)-b(Tx)^2+O(e(1+T^2))\le a^2/b+o(1).
```

The error tends uniformly to zero as $`M`$ tends to infinity. On a step first crossing $`M`$, the value of $`T`$ is at most $`\Delta t=O(e)`$ and the bound can start from zero. Since $`e'/D\sim e`$, induction proves the lower comparison for every $`c\lt b/a^2`$ at large enough $`M`$.

The critical schedule has $`x=a/(bR)`$ once the cap is inactive, with $`R=L+\log(b/e)`$. Substitution gives $`(R'^2-H_1 R^2)/e\to a^2/b`$. Therefore $`c'R^2`$ is an upper comparison for the recurrence at large $`t`$ for any $`c'\gt b/a^2`$. Any excess over it at the starting stage is multiplied by the later $`H_1`$ factors. The expansions give $`\log H_1/\Delta t\sim 1/R`$. Comparing the stage sum with the integral of $`1/R`$ shows that the product is $`O(R^{1+\nu})`$ for any fixed $`\nu\gt 0`$, and hence is $`o(R^2)`$. This allows $`c'`$ to approach $`b/a^2=1/(4s)`$.

### Below the threshold

Set $`\gamma=\alpha=b/s\gt 1`$. The first two terms in the expansion of $`\log H_\alpha`$ cancel, leaving $`[\alpha bx+O(e)]u`$. When $`x`$ is bounded away from zero this is positive for sufficiently small $`e`$. For small $`x`$, the expansion of $`\Delta t`$ gives a lower bound that is a positive multiple of $`u`$. In either case $`\log H_\alpha\ge -C e\Delta t`$ for a constant $`C`$. Its negative bound is summable because $`e\Delta t\le 2(e-e')`$ for small $`e`$. Discarding the positive additive costs in the recurrence then yields a positive lower bound on $`e^\alpha W`$ that holds for every path.

For the power schedule $`x=k e^\delta`$ at small $`e`$, the increment $`\Delta t`$ is of order $`e^{1+\delta}`$. Beginning a tail of this schedule at $`e_0`$, comparison with integrals over $`t`$ gives

```math
\sum |\log H_\alpha|=O(e_0^{\min(\delta,1)}),\qquad \sum e'^\alpha/D=O(e_0^{\alpha-1-\delta}).
```

Both series are finite because $`0\lt\delta\lt\alpha-1`$. This proves the matching upper order. It also gives convergence for the optimal normalized value. Take near-optimal finite paths along a sequence of targets approaching the liminf of $`\epsilon^\alpha V(\epsilon)`$, and extend each path with the power schedule. The crossing ratio tends to one. As the endpoint of the finite path goes to zero, the tail multiplier is bounded above by a quantity tending to one and the tail contribution goes to zero. These paths reach every smaller target, so the limsup cannot exceed the liminf. The proof gives a positive finite limit without a closed-form coefficient in this regime.
