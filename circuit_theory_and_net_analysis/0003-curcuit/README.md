# 0003 circuit example

## Experiment No 1

### Components
- Resistor 10R. Tolerance: ±1% 1/4W, 3x
- AAA battery holder
- Duracell AAA LR03/MN2400 1.5V Alkaline

![Circuit photo #1](../../data/hw-experiments/20261223_225801-0003-circuit-expt-no-1.jpg)
![Circuit photo #2](../../data/hw-experiments/20261227_210348-0003-circuit-expt-no-1.jpg)
![Circuit photo #3](../../data/hw-experiments/20261227_211506-0003-circuit-expt-no-1.jpg)

### Math
#### Parallel resistance rule
$R_{total} = (\frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3})^{-1} = \frac{1}{\frac{1}{10} + \frac{1}{10} + \frac{1}{10}} = \frac{1}{0.3} = 3.33333 \text{ Ω}$

#### Ohm's Law
$I = \frac{V}{R} = \frac{1.5V}{3.33333Ω} = 0.45\text{ A} = 450\text{ mA}$

$P = \frac{V^2}{R} = \frac{1.5^2V}{3.33333Ω} = \frac{2.25}{3.33333} = 0.675\text{ W}$

#### Other calculations
__Voltage drop__:

$I_{\text{branch}} = \frac{I_{\text{total}}}{3} = \frac{0.45}{3} = 0.15\text{ A}$

$V_{\text{branch}} = I_{\text{branch}} \cdot R = 0.15\text{ A} \cdot 10\text{ }\Omega = 1.5\text{ V}$

### Measurements
| Measurement | Theoretical (Ideal 1.5 V) | Measured (GVDA GD188) | Difference |
| --- | --- | --- | --- |
| R1 (1st resistor) | 1500 mV | 1023 mV | −477 mV |
| R2 (2nd resistor) | 1500 mV | 990 mV | −510 mV |
| R3 (3rd resistor) | 1500 mV | 985 mV | −515 mV |

![RIGOL exported waveform](../../data/hw-experiments/20261227_2120-RigolDS0-0003-circuit-expt-no-1.csv)

## References
- [Basic Electronics For Beginners by The Organic Chemistry Tutor](https://youtu.be/uXr4lXYjXuU?list=PL0o_zxa4K1BV9E-N8tSExU1djL6slnjbL&t=449)
- https://www.omnicalculator.com/physics/ohms-law
- https://www.inchcalculator.com/ohms-law-calculator/
- https://www.allaboutcircuits.com/tools/electrical-energy-calculator/
- https://www.omnicalculator.com/physics/resistor-wattage
- https://www.omnicalculator.com/physics/parallel-resistor
- https://www.omnicalculator.com/physics/resistor-voltage-drop
- https://www.omnicalculator.com/physics/voltage-drop
- https://www.omnicalculator.com/physics/voltage-divider
- https://www.allaboutcircuits.com/tools/voltage-divider-calculator/
