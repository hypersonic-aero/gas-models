"""Thermodynamic and transport models for gases.

Modules:
    - thermo: gas models (PerfectGas, ParkAir, EquilibriumAir)
    - transport: viscosity laws (Sutherland and its low-temperature
      variants, Keyes, PowerLaw)
    - registry: gas name -> (thermo model, transport model), get_gas()
    - constants: gas constants of air (U.S. Standard Atmosphere, 1976)
"""

# --------------------------------------------------
# load necessary modules
# --------------------------------------------------
from importlib.metadata import PackageNotFoundError, version

# --------------------------------------------------
# load version
# --------------------------------------------------
# read installed package metadata when available
try:
    __version__ = version("gas-models")
except PackageNotFoundError:
    # default for source-tree execution where package metadata is absent
    __version__ = "0+unknown"
