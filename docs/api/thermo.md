# Thermo Models

Thermodynamic models of a gas: gas constant, specific heats and equation of state.

## Available Models

| Class | Description | Presets |
|-------|-------------|---------|
| `PerfectGas` | Calorically perfect gas (constant \(\gamma\) and \(R\)) | `.air()`, `.nitrogen()`, `.custom(gamma, r_gas, name)` |
| `ParkAir` | Air with vibrational excitation (harmonic oscillator) | `.air()` |
| `EquilibriumAir` | Air in chemical equilibrium (curve fits) | `.air()` |

## Methods

All thermo models provide:

| Method | Returns | Description |
|--------|---------|-------------|
| `r_gas(temp, pres)` | `float` | Specific gas constant [J/(kg K)] |
| `gamma(temp, pres)` | `float` | Specific heat ratio [-] |
| `cp(temp, pres)` | `float` | Specific heat at constant pressure [J/(kg K)] |
| `cv(temp, pres)` | `float` | Specific heat at constant volume [J/(kg K)] |
| `sound_speed(temp)` | `float` | Speed of sound [m/s] |
| `density(pres, temp)` | `float` | Density [kg/m^3] |
| `pressure(dens, temp)` | `float` | Pressure [Pa] |
| `temperature(pres, dens)` | `float` | Temperature [K] |

The property methods take temperature [K] and pressure [Pa] for every model, so
the models can replace each other: `PerfectGas` ignores both, `ParkAir` ignores the
pressure. `EquilibriumAir.sound_speed` evaluates \(\gamma\) and \(R\) at 1 atm, and
its `pressure` and `temperature` iterate, because \(Z\) depends on both.

A temperature that is not positive, or a negative pressure or density, raises
`ValueError`.

## Usage

```python
from gas_models.thermo import EquilibriumAir, ParkAir, PerfectGas

temp = 2500.0    # K
pres = 101325.0  # Pa

# specific heat ratio of the three models at 2500 K and 1 atm
gamma_perfect = PerfectGas.air().gamma(temp, pres)          # 1.4
gamma_park = ParkAir.air().gamma(temp, pres)                # 1.296
gamma_equilibrium = EquilibriumAir.air().gamma(temp, pres)  # 1.285

# a custom perfect gas
argon = PerfectGas.custom(gamma=5.0 / 3.0, r_gas=208.13, name="argon")
dens = argon.density(pres, 300.0)
```

## Theory

See [Gas Models](../theory/gas-models.md) for the underlying formulas.
