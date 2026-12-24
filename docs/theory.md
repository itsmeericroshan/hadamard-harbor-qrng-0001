# Quantum principles used

## Qubit initialization

The circuit starts with one qubit in the computational basis state `|0⟩`.

## Hadamard gate

The Hadamard gate transforms the initial state into an equal superposition:

`H|0⟩ = (|0⟩ + |1⟩) / √2`.

The ideal Born-rule probabilities for computational-basis measurement are:

- `P(0) = |1/√2|² = 1/2`
- `P(1) = |1/√2|² = 1/2`

## Measurement

Measurement produces a classical result, either 0 or 1. Repeating the circuit for multiple shots gives a finite sequence of outcomes. Finite samples fluctuate; exactly equal counts are not expected on every run.

## Shannon entropy

For the observed proportions `p(0)` and `p(1)`, the application calculates the plug-in binary Shannon entropy:

`H = -p(0) log₂ p(0) - p(1) log₂ p(1)`

A value of 1 bit per outcome occurs when the observed proportions are exactly 50/50. This statistic alone does not detect every form of dependence or establish true randomness.

## Simulation versus physical randomness

standard-library sampler simulates the circuit on classical hardware. Its simulator uses classical computational processes to model the ideal circuit's measurement distribution. It is useful for learning circuit construction and measurement statistics, but its output must not be represented as a measurement from a physical quantum processor. It is not a certified hardware entropy source or a cryptographic random-number generator.
