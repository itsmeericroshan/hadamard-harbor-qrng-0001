# Methodology

1. Create a circuit with one quantum bit and one classical bit.
2. Begin in the default computational basis state `|0⟩`.
3. Apply a Hadamard gate to the qubit.
4. Measure the qubit into the classical bit.
5. Transpile the circuit for standard-library sampler Simulator.
6. Execute the circuit for the selected number of shots with measurement memory enabled.
7. Validate the returned memory and convert each single-bit outcome into an integer 0 or 1.
8. Calculate the observed counts, empirical probabilities, and plug-in Shannon entropy.
9. Compare observed balance descriptively with the ideal 0.5 probability, without treating the check as certification.
10. Display results and allow CSV/JSON export.

A simulator seed may be supplied for repeatable demonstration runs. The seed makes a simulator run reproducible within a compatible environment; it is not a source of physical entropy.
