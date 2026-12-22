# gas-models

`gas_models` holds thermodynamic and transport models for gases, for compressible-flow calculations.

## Features

- **Thermo models** (`gas_models.thermo`): calorically perfect gas, air with vibrational excitation (Park), and air in chemical equilibrium with dissociation
- **Transport models** (`gas_models.transport`): viscosity laws (Sutherland and two low-temperature variants, Keyes, power law), created by name and stored as plain data
- **Registry** (`gas_models.registry`): a gas name gives its thermo and transport model
- **Constants** (`gas_models.constants`): the gas constants of air of the U.S. Standard Atmosphere, 1976

## Quick Start

Install the [PyPI package](https://pypi.org/project/gas-models/) (see [Installation](installation.md) for detailed instructions).
```bash
pip install gas-models
```

Get the models of a gas by name and evaluate them (see [API Reference](api/index.md) for every model and method)
```python
from gas_models.registry import get_gas

# thermo and transport model of air
gas, transport = get_gas("air")

# properties at 220 K and 2.5 kPa
temp = 220.0
pres = 2500.0
dens = gas.density(pres, temp)       # 0.03959 kg/m^3
sound_speed = gas.sound_speed(temp)  # 297.3 m/s
mu = transport.mu(temp)              # 1.440e-05 Pa s
```

## License

GNU General Public License v3.0 or later. See
[LICENSE](https://github.com/hypersonic-aero/gas-models/blob/main/LICENSE) for the
complete license terms.
