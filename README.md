# Experiments with hardware and electronics

## Setup
⚠️ Execute at repo root location.

Delete symlink.
```bash
ls -ld data
unlink data
```
⚠️ Assume the data is in the separate git repo.
```bash
ln -s $HOME/java-experiments/data data
```
Make an alias for KiCad CLI
```bash
alias kicad-cli='/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'
```

## Filesystem commands cheat sheet
```bash
ls data/hw-experiments/*0001-circuit*
```
Print the whole path
```bash
ls -d1 "$PWD/"data/hw-experiments/*0001-circuit*
```

## Formula sheet
### Kirchhoff's Current Law (KCL)
Series current rule:

$I_1 = I_2 = I_3$

Parallel junction:

$I_{total} = I_1 + I_2 +  I_3$

### Parallel resistance rule
$R_T = (\frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3})^{-1}$

Where $R_T$ is the total equivalent resistance.

### Miscellaneus
**Voltage Divider:**
$V_{out} = V_{in} * \frac{R_2}{R_1 + R_2}$

Or when there are more than 2, pick the resistor and divede by total:

$V_{out} = V_{in} * \frac{R}{R_{total}}$
