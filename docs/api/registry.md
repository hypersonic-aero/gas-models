# Registry and Constants

## Gas Registry

`gas_models.registry` maps a gas name to its thermo model and its default transport model:

| Name | Thermo model | Transport model |
|------|--------------|-----------------|
| `"air"` | `PerfectGas.air()` | `Sutherland.air()` |
| `"nitrogen"`, `"n2"` | `PerfectGas.nitrogen()` | `Sutherland.nitrogen()` |

| Function | Returns | Description |
|----------|---------|-------------|
| `get_gas(name)` | `(PerfectGas, Sutherland)` | Thermo and transport model of the gas |
| `available_gases()` | `list[str]` | Names accepted by `get_gas`, sorted |

Names are case-insensitive. An unknown name raises `ValueError` that lists the
available names.

```python
from gas_models.registry import available_gases, get_gas

gas, transport = get_gas("n2")
names = available_gases()  # ['air', 'n2', 'nitrogen']
```

## Constants

`gas_models.constants` holds the gas constants of air adopted by the U.S. Standard
Atmosphere, 1976:

| Name | Value | Description |
|------|-------|-------------|
| `R_STAR` | 8314.32 J/(kmol K) | Universal gas constant \(R^*\) |
| `M0_AIR` | 28.9644 kg/kmol | Sea-level mean molecular weight of air \(\mathcal{M}_0\) |
| `R_AIR` | \(R^*/\mathcal{M}_0\) = 287.0531 J/(kg K) | Specific gas constant of air |

`PerfectGas.air()`, `ParkAir` and `EquilibriumAir` (for undissociated air) use
`R_AIR`. See [Gas Properties](../theory/gas-properties.md).
