# gas-models

Thermodynamic and transport models for gases.

[![Test](https://github.com/hypersonic-aero/gas-models/actions/workflows/test.yml/badge.svg)](https://github.com/hypersonic-aero/gas-models/actions/workflows/test.yml)
[![PyPI](https://img.shields.io/pypi/v/gas-models)](https://pypi.org/project/gas-models/)
[![Docs](https://img.shields.io/badge/docs-zensical-blue)](https://hypersonic-aero.github.io/gas-models/)
[![License](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-≥3.11-blue.svg)](https://www.python.org/downloads/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

`gas_models` holds the gas models for compressible-flow calculations:

- **Thermo models** (`gas_models.thermo`): calorically perfect gas, air with
  vibrational excitation (Park), and air in chemical equilibrium with dissociation
- **Transport models** (`gas_models.transport`): viscosity laws (Sutherland and two
  low-temperature variants, Keyes, power law), created by name and stored as plain data
- **Registry** (`gas_models.registry`): a gas name gives its thermo and transport model
- **Constants** (`gas_models.constants`): the gas constants of air of the U.S. Standard
  Atmosphere, 1976

## Install

```bash
pip install gas-models
```

## Example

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

## Documentation

Full documentation: https://hypersonic-aero.github.io/gas-models

## License

GNU General Public License v3.0 or later. See [LICENSE](LICENSE) for the
complete license terms.
