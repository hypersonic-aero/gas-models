# Transport Models

Viscosity models for computing temperature-dependent transport properties.

## Available Models

| Class | Description | Presets |
|-------|-------------|---------|
| `Sutherland` | Standard Sutherland's law | `.air()`, `.nitrogen()` |
| `SutherlandLowTemp` | Low-temperature corrected | `.air()` |
| `SutherlandBlended` | Smooth polynomial blend | `.air()` |
| `Keyes` | High-temperature model | `.air()`, `.nitrogen()` |
| `PowerLaw` | Simple power law | `.air(m=0.76)` |

## Methods

All transport models provide:

| Method | Returns | Description |
|--------|---------|-------------|
| `mu(temp)` | `float` | Dynamic viscosity [Pa s] |
| `nu(temp, dens)` | `float` | Kinematic viscosity [m^2/s] |
| `dmudt(temp)` | `float` | Viscosity temperature derivative [Pa s / K] |

## Usage

```python
from gas_models.transport import Sutherland

# create model
model = Sutherland.air()

# compute viscosity at 300 K
T = 300.0
mu = model.mu(T)           # ~1.85e-5 Pa s
dmudt = model.dmudt(T)     # derivative for CFD applications
nu = model.nu(T, 1.2)      # kinematic viscosity at 1.2 kg/m^3
```

### Custom Parameters

```python
from gas_models.transport import Sutherland

# custom gas
model = Sutherland.custom(
    mu_ref=1.8e-5,
    T_ref=300.0,
    S=120.0,
)
```

### Model Selection

```python
from gas_models.transport import (
    Sutherland,
    SutherlandLowTemp,
    SutherlandBlended,
    Keyes,
    PowerLaw,
)

# standard (moderate temperatures)
model = Sutherland.air()

# low-temperature flows (cryogenic, expansion tunnels)
model = SutherlandLowTemp.air()

# smooth derivative (CFD stability)
model = SutherlandBlended.air()

# high-temperature (hypersonic)
model = Keyes.air()

# simplified analysis
model = PowerLaw.air(m=0.76)
```

## Registry and Serialization

Models can be created by name and stored as plain data (for example in a config
or results file):

| Function | Returns | Description |
|----------|---------|-------------|
| `get_transport_model(model_type, fluid="air", **parameters)` | model | Preset for the fluid, or a model with the given parameters |
| `available_transport_models()` | `list[str]` | Names accepted by `get_transport_model` |
| `transport_model_to_spec(model)` | `TransportSpec` | Model type and parameters of a model |
| `transport_model_from_spec(spec)` | model | Model rebuilt from a `TransportSpec` |
| `transport_model_from_dict(data)` | model | Model rebuilt from `TransportSpec.to_dict()` data |

```python
from gas_models.transport import (
    get_transport_model,
    transport_model_from_dict,
    transport_model_to_spec,
)

# model by name: the preset for a fluid, or explicit parameters
model = get_transport_model("sutherland")  # Sutherland.air()
model = get_transport_model("keyes", fluid="nitrogen")
model = get_transport_model("power_law", mu_ref=1.716e-5, T_ref=273.15, m=0.7)

# to plain data and back
spec_dict = transport_model_to_spec(model).to_dict()
# {'type': 'power_law', 'parameters': {'mu_ref': 1.716e-05, 'T_ref': 273.15, 'm': 0.7}}
model_back = transport_model_from_dict(spec_dict)
```

The model names are `sutherland`, `sutherland_low_temp`, `sutherland_blended`,
`keyes` and `power_law`.

## Theory

See [Transport Theory](../theory/transport.md) for the underlying formulas.
