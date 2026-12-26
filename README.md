# Quantum Weak-Swap Purification

How much quantum memory does it take to recover an unknown pure state from noisy copies arriving one at a time? A **weak SWAP measurement** purifies the state while holding just one data register between arrivals. Each accepted step uses a fresh copy and makes the retained state purer. The measurement gets weaker as the retained state improves.

The optimal expected copy count for this filter with discard on rejection has a sharp threshold in the input signal weight. Write `s` for the signal weight and `b = (1 − s)(1 − 1/d)` for the raw infidelity. Above `s = b`, the cost is proportional to inverse target infidelity. At `s = b` it has an additional squared logarithm. Below `s = b` it grows as the inverse target infidelity to the power `b/s`. The count includes all failed attempts. A round uses the retained register, one incoming register, and a disposable control qubit. [Optimal cost and schedules](science/signal-threshold.md)

For fixed signal weight greater than one half, the inverse-infidelity bound holds with a constant independent of dimension. The output is a physical state on the retained register.

| Dimension | Target infidelity | Weak-SWAP expected copies | Measure-and-prepare lower bound |
| --- | ---: | ---: | ---: |
| 2 | 0.01 | 19.7 | 98 |
| 16 | 0.01 | 47.1 | 1,484 |

These are ideal-model calculations at signal weight 0.80. The benchmark permits collective measurements and adaptive stopping, then prepares the output from the classical record. See [the benchmark and its scope](science/measure-prepare.md).

## How much storage noise can one qubit tolerate?

Take qubits of spectrum $`(3/4,1/4)`$. Replace the stored qubit by $`I/2`$ independently with probability $`N^{-3/2}`$ in every gap, without a flag. Even with unlimited retries, the restart filter has an infidelity floor asymptotic to $`N^{-3/4}/\sqrt{2}`$. A different operation on the same size memory attains $`(1+o(1))/N`$ using exactly $`N`$ copies. It estimates the axis, amplifies the correction by coherent exchange, then damps the stored excitation before release.

[Exact filter floor and comparison](science/noisy-comparison.md) · [General one-qubit threshold in Quantum Purification Memory](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/main/science/noisy-memory.md)

## Run the weak SWAP protocol

1. **Plan the accepted stages.** Given the dimension `d`, signal weight `s` and target infidelity, start from the fresh-copy overlap `p = s + (1 − s)/d`. Choose the [schedule for the input signal](science/signal-threshold.md#schedules). Precompute the strengths and the stopping stage using the [accepted-state update](science/weak-swap.md#one-round). The controller tracks the modeled overlap by counting consecutive successes in the current attempt.
2. **Load one copy and filter each arrival.** Put the first raw copy in memory. For each next copy, initialize a control qubit to zero and apply `Ry(2 arcsin(sqrt(u)))` at the strength `u` for the current stage. SWAP the two data registers conditioned on control one, undo the rotation and measure the control in the zero–one basis.
3. **Keep or restart.** On zero, discard the incoming register, keep the stored qudit and advance one stage. On one, discard both registers and start the schedule again with the next raw copy. Return the stored qudit as soon as the modeled infidelity meets the target, including immediately after loading if the raw copy already qualifies. The control bit governs the schedule. The data qudit stays unmeasured.

Each filter uses one controlled register SWAP and a disposable control. Count every raw copy, including those used on failed attempts. The [worked first step](learning/TUTORIAL.md#work-through-the-first-step) gives an example with `d = 2` and `s = 0.8`.

## Read the science

- [Model and results](science/model.md) defines the input stream, the output guarantee and the resource counts.
- [The weak SWAP instrument](science/weak-swap.md) derives the exact update and explains the fidelity ceiling of repeatedly projecting onto the symmetric subspace.
- [Sample cost](science/sample-cost.md) proves the scaling, including failed attempts and the dimension-uniform bound.
- [Signal threshold](science/signal-threshold.md) gives matching achievable costs and converses for all three signal regimes.
- [Storage noise](science/robustness.md) analyzes an independent depolarization model for the retained system.
- [Related work](references/RELATED_WORK.md) compares the protocol with recursive and collective purification.

## Study and reproduce

Start with the [30-milestone map](learning/MILESTONES.md), the [Watrous bridge](learning/WATROUS_BRIDGE.md), or the [self-study tutorial](learning/TUTORIAL.md). The [reading guide](llms.txt) maps questions to proofs and checks.

Run the finite checks from the repository root with:

```bash
python3 verification/check_protocol.py
python3 verification/check_signal_threshold.py
python3 verification/check_storage_comparison.py
```

See the [verification guide](verification/README.md) for what the checks cover.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
