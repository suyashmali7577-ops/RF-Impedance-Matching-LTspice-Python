# RF Impedance Matching: LTspice + Python

Matching a 20 + j15 Ω load to a 50 Ω source at 100 MHz using an L-network.

## Circuits
### Matched circuit (with L-network)
![Matched schematic](MATCHED%20LTSPICE%20SCHEMATIC.png)

### Unmatched circuit (baseline)
![Unmatched schematic](unmatched%20ltspice%20schematic.png)

## Python results
![Return loss and VSWR](Figure_1.png)

## LTspice results
![Matched](ltspice_matched.Png.png)
![Unmatched](ltspice_unmatched.png.png)

## Summary
- **Problem:** An unmatched 20 + j15 Ω load in a 50 Ω system reflects a large part of the signal (return loss 6.6 dB, VSWR 2.76).
- **Solution:** Designed a 100 MHz L-network (shunt Cp = 39 pF at the input, series Ls = 15.1 nH). Return loss at 100 MHz improved to 53 dB (VSWR ≈ 1.00). Verified in both LTspice and Python.
- **Engineering trade-off:** A ±5% component tolerance sweep reduces return loss to about 29 dB (28.8 to 29.6 dB), and the match degrades quickly away from 100 MHz. This shows why RF systems that must stay matched, such as plasma generators in semiconductor fabs, use variable tuning capacitors.

## Files
- `unmatched_rf.asc`: LTspice baseline circuit
- `matched_rf.asc`: LTspice circuit with the L-network
- `analyze_match.py`: Python analysis and plots

## How to run
Install the libraries with `pip install numpy matplotlib`, then run `python analyze_match.py`.
