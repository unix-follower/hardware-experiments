# 0002 circuit example

## Setup
```shell
# Assume the start location is a git repo root
cd circuit_theory_and_net_analysis/0002-circuit/
mkdir -p .tmp
export APP_TMP_DIR=$(pwd)/.tmp
```

## Experiment No 1

### Components
- Resistor 10R. Tolerance: ±1% 1/4W, 3x
- AAA battery holder
- Duracell AAA LR03/MN2400 1.5V Alkaline

### Math
#### Ohm's Law
Series Resistor:
$R = R_1 + R_2 + R_3 = 10 + 10 + 10 = 30\text{ Ω}$

$I = \frac{V}{R} = \frac{1.5V}{30Ω} = 0.05\text{ A} = 50\text{ mA}$

#### Power Dissipation
$P = \frac{V^2}{R} = \frac{1.5^2}{30} = \frac{2.25}{30} = 0.075\text{ W}$

### Measurements
| Measurement | Theoretical (Ideal 1.5 V) | Measured (GVDA GD188) | Difference |
| --- | --- | --- | --- |
| R1 (1st resistor) | 500.0 mV | 455.5 mV | −44.5 mV |
| R2 (2nd resistor) | 500.0 mV | 455.9 mV | −44.1 mV |
| R3 (3rd resistor) | 500.0 mV | 450.0 mV | −50.0 mV |
| R1 + R2 | 1,000.0 mV | 906.0 mV | −94.0 mV |
| R2 + R3 | 1,000.0 mV | 900.0 mV | −100.0 mV |
| All 3 (R1 + R2 + R3) | 1,500.0 mV | ~1,379–1,382 mV (avg 1,380.5 mV) | −119.5 mV |

- ![RIGOL exported waveform](../../data/hw-experiments/20261221_2215-RigolDS0-0002-circuit-expt-no-1.csv)
- ![RIGOL exported waveform](../../data/hw-experiments/20261220_2115-RigolDS0-0002-circuit-expt-no-1.csv)

## Graph theory
```shell
kicad-cli sch export netlist --format kicadxml --output $APP_TMP_DIR/0002-circuit.xml 0002-circuit.kicad_sch
dot -Tsvg 0002-circuit.dot -o $APP_TMP_DIR/0002-circuit.svg
```

## References
- [Basic Electronics For Beginners by The Organic Chemistry Tutor](https://youtu.be/uXr4lXYjXuU?list=PL0o_zxa4K1BV9E-N8tSExU1djL6slnjbL&t=307)
- https://www.omnicalculator.com/physics/ohms-law
- https://www.inchcalculator.com/ohms-law-calculator/
- https://www.allaboutcircuits.com/tools/electrical-energy-calculator/
- https://www.omnicalculator.com/physics/resistor-wattage
- https://www.omnicalculator.com/physics/series-resistor
