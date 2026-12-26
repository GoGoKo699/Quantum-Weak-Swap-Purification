# What one noisy qubit can do

At replacement probability $`\lambda=N^{-3/2}`$, the best possible error of the restart filter is bounded below by $`(1+o(1))N^{-3/4}/\sqrt{2}`$, even with unlimited retries. A receiver that estimates the axis and then exchanges excitations reaches $`(1+o(1))/N`$ with exactly $`N`$ inputs and the same one-qubit storage. The difference comes from the operations on that qubit.

## Match the storage clock

Set $`d=2`$, $`s=1/2`$ and $`p=3/4`$. The inputs are independent copies of $`P/2+I/4`$ for one unknown pure target $`P`$. At every gap between arrivals, independently replace the retained qubit by $`I/2`$ with probability $`\lambda`$. There is no replacement flag. A stored raw seed crosses a noisy gap before the first filter. An output released immediately crosses no further gap. A discarded memory carries no information across the gap. Classical records persist without noise.

We compare worst-axis infidelity, the supremum over $`P`$ of one minus the mean output overlap. Every run must return a state. For the [weak SWAP instrument](weak-swap.md), the only choices are the strength, whether to keep filtering or restart, and when to return the held state. Rejection discards both inputs. One may also return a fresh raw seed. The lower bound below holds even when the controller can use a random number of copies with finite expectation. Under a fixed budget, all failures count and the controller must arrange a valid output by the deadline. The general receiver may use arbitrary operations with one persistent qubit and unlimited classical memory.

## Exact restart floor with immediate release

For $`0\lt\lambda\lt 1/8`$, define

```math
\begin{aligned}
A(e)&=e-e^2+\lambda(1/4-e), & B(e)&=1/4-e^2,\\
A(e_*)^2&=4\lambda(1/2-e_*)B(e_*), & 0&\lt e_*\lt 1/4 .
\end{aligned}
```

Among policies with finite expected copy count, the infimum of the filter's output infidelity is

```math
E_{\rm restart}(\lambda)=\frac{e_*-\lambda/2}{1-\lambda}
=\sqrt{\lambda/2}+O(\lambda).
```

The same expression is a lower bound at every fixed horizon. Here $`e_*`$ describes the state **after storage**, and $`E_{\rm restart}`$ describes immediate release. The interval on $`\lambda`$ suffices for the small-noise comparison.

### Why no accepted path can cross the bound

Let $`e=1-r`$ immediately before a filter of strength $`u`$. Write $`F(r,u)`$ for the accepted population, $`D=1-2u(1-u)(1/4+e/2)`$ for acceptance probability and $`H(r,u)=(1-\lambda)F(r,u)+\lambda/2`$ for population after one more gap. The [one-round update](weak-swap.md#one-round) gives

```math
D[H(r,u)-r]=A(e)u-B(e)u^2-\lambda(1/2-e).
```

On $`[0,1/4]`$, the square of $`A`$ increases strictly and the right side of the defining equation for $`e_*`$ decreases strictly. At zero the two values are $`\lambda^2/16`$ and $`\lambda/2`$. At $`1/4`$ they are $`9/256`$ and $`3\lambda/16`$. Hence there is exactly one root in the specified interval.

At $`r_*=1-e_*`$, the quadratic in $`u`$ is $`-B(e_*)(u-u_*)^2`$, where

```math
u_*=\frac{A(e_*)}{2B(e_*)}=\sqrt{\frac{\lambda}{1/2+e_*}}\lt\frac12.
```

Thus $`H(r_*,u)\le r_*`$ even if strengths up to one are allowed. For fixed strength, both $`F`$ and $`H`$ are nondecreasing in the stored population before the filter throughout $`[0,1]`$ by the [fractional-linear formula](robustness.md#the-storage-noise-floor). The noisy seed has population $`3/4-\lambda/4\lt r_*`$. Induction bounds every stored population by $`r_*`$, including after adaptive restarts and idle gaps. An idle gap mixes the current population with $`1/2`$.

For a final acceptance without storage this gives

```math
F(r,u)\le F(r_*,u_*)=\frac{r_*-\lambda/2}{1-\lambda}.
```

Returning a stored state or an immediate raw seed also obeys this bound, since its right side exceeds $`r_*\gt 3/4`$. These are bounds on states conditioned on observable herald histories, with hidden replacements averaged out. Averaging over the histories preserves the inequality.

### Why the infimum is sharp

Use the same $`u_*`$ at every step. On $`[e_*,1/4+\lambda/4]`$, $`A`$ is increasing, $`B`$ is decreasing and $`-\lambda(1/2-e)`$ is increasing. The displayed quadratic at $`u_*`$ therefore increases strictly from zero. Starting at the noisy seed, successive acceptances followed by storage increase the population toward $`r_*`$ without crossing it. Continuity and strict increase below $`r_*`$ force convergence to that value.

Stop immediately at a prescribed number of consecutive successes. Any finite such path has positive probability and bounded attempt length. Repeating attempts until success costs finitely many copies in expectation, including the seeds and failures. As the prescribed length grows, the last output tends to the stated infimum. This argument gives no fixed-budget attainment claim.

Finally, the root equation implies $`e_*=O(\sqrt\lambda)`$ since $`A(e)\ge 3e/4`$ on the root interval. Taking its positive square root gives $`e_*=\sqrt{\lambda/2}+O(\lambda)`$. This recovers the [general small-noise coefficient](robustness.md) with the seed and release conventions made explicit.

## Why a learned axis changes the result

The [one-qubit threshold proof in Quantum Purification Memory](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/main/science/noisy-memory.md) allows measurements that learn the axis. It proves that the optimal coefficient one is attainable exactly when $`N\lambda\to0`$, with the protocol tuned to the noise rate or a known upper bound satisfying the same condition. Here is how the separation works at $`\lambda=N^{-3/2}`$.

1. Estimate the axis by measuring $`m=\lfloor N^{9/10}\rfloor`$ pilots along three Pauli axes. Keep the estimate classically. Initialize the memory in its estimated ground state at the first remaining arrival.
2. In that basis rotate the two one-excitation states of memory and input by angle $`2L/(N-m)`$, with $`L=N^{1/3}`$. Choose the sign to add the input coherence to the memory. Discard each spent input.
3. At the last arrival damp the excited population by $`L^{-2}`$ toward the estimated ground state. This multiplies coherence by $`L^{-1}`$. Return the qubit on every run.

The larger angle amplifies a small correction to the estimated direction. The final damping restores its scale and suppresses population left by replacements. For intuition, let $`v`$ be the target's excited population in the pilot frame. Uniform pilot moments satisfy $`\mathbb E v^k=O(m^{-k})`$ for fixed positive integers $`k`$. With $`M=N-m`$, the exchange analysis bounds the bias contribution after damping by $`O(L^2/m^2+L^4/m^3)`$ and the additional remainder by $`O((L^2/m+L^2/M)/M)`$. After multiplying by $`N`$, these are $`O(N^{-2/15})`$ and $`O(N^{-7/30})`$ respectively.

On a run with a replacement during the exchange stage the final excited population is at most $`L^{-2}`$, so the infidelity is at most $`2(v+L^{-2})`$. Such runs have probability at most $`N\lambda`$ independently of the pilot estimate. Their contribution to scaled infidelity is $`O(N^{-1/6})`$. The leading term from the fresh inputs is $`1/(N-m)`$ before scaling.

The converse tracks the sensitivity to two rotations that tilt the target axis. Each gap can reduce that sensitivity. A classical record contributes equally to the two opposite complex derivatives. The quantum contribution depends on which derivative is used, and unflagged storage noise reduces the advantage of the better direction. At $`\lambda=1/N`$ this yields, for every one-qubit receiver of worst-axis error $`R_N`$,

```math
\liminf_{N\to\infty}N R_N\ge\frac{3}{\log 2+2/3}\approx 2.20618 .
```

This is a lower bound on the boundary coefficient. Its exact value remains open. The exact filter floor above has a different scope. For $`\lambda=N^{-3/2}`$, the ratio of that floor to $`1/N`$ grows as $`N^{1/4}/\sqrt{2}`$.

[Finite checks](../verification/README.md) · [Related work and source version](../references/RELATED_WORK.md)
