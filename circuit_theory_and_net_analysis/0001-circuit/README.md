# 0001 circuit example
## Setup
```shell
# Assume the start location is a git repo root
cd circuit_theory_and_net_analysis/0001-circuit/
mkdir -p .tmp
export APP_TMP_DIR=$(pwd)/.tmp
```

## Experiment No 1

### Components
- Resistor 10R. Tolerance: ±1% 1/4W
- AAA double sided battery holder 8*1.5V
- Duracell AAA 12 LR03/MN2400 1.5V Alkaline, 8x

### Math
#### Ohm's Law
$I = \frac{V}{R} = \frac{12V}{10Ω} = 1.2\text{ A} = 1200\text{ mA}$
#### Power Dissipation
The resistor overheated, started smoking.

$P = \frac{V^2}{R} = \frac{12^2}{10} = \frac{144}{10} = 14.4\text{ W}$


## Experiment No 2

### Components
- Resistor 10R. Tolerance: ±1% 1/4W
- AAA double sided battery holder 8*1.5V
- Duracell AAA LR03/MN2400 1.5V Alkaline

![Circuit photo](../../data/hw-experiments/20261219_212559-0001-circuit-expt-no-2.jpg)

### Math
#### Ohm's Law
$I = \frac{V}{R} = \frac{1.5V}{10Ω} = 0.15\text{ A} = 150\text{ mA}$

$V = \sqrt{P*R} = \sqrt{\frac{1}{4}*10} = 1.58113883\text{ V}$
#### Power Dissipation
Safe to use with that resistor.

$P = \frac{V^2}{R} = \frac{1.5^2}{10} = \frac{2.25}{10} = 0.225\text{ W}$

### Measurements
GVDA GD188 reading
| Voltage (V) |
|--|
|~1.280 to 1.300|

![RIGOL exported waveform](../../data/hw-experiments/20261220-0906-RigolDS0-0001-circuit-expt-no-2.csv)

## Experiment No 3

### Components
- Resistor 1K. Tolerance: ±1% 1/4W
- AAA double sided battery holder 8*1.5V
- Duracell AAA 12 LR03/MN2400 1.5V Alkaline, 8x

### Math
#### Ohm's Law
$I = \frac{V}{R} = \frac{12V}{1000Ω} = 0.012\text{ A} = 12\text{ mA}$
#### Power Dissipation
$P = \frac{V^2}{R} = \frac{12^2}{1000} = \frac{144}{1000} = 0.144\text{ W} = 144\text{ mW}$

### Measurements
GVDA GD188 reading
| Voltage (V) |
|--|
|~11.57 to 11.58|


## Graph theory
```shell
alias kicad-cli='/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'
kicad-cli sch export netlist --format kicadxml --output $APP_TMP_DIR/0001-circuit-net.xml 0001-circuit.kicad_sch
dot -Tsvg 0001-circuit.dot -o $APP_TMP_DIR/0001-circuit.svg
```

## References
- [Basic Electronics For Beginners](https://youtu.be/uXr4lXYjXuU?list=PL0o_zxa4K1BV9E-N8tSExU1djL6slnjbL&t=153)
- https://www.omnicalculator.com/physics/ohms-law
- https://www.inchcalculator.com/ohms-law-calculator/
- https://www.allaboutcircuits.com/tools/electrical-energy-calculator/
- https://www.omnicalculator.com/physics/resistor-wattage
