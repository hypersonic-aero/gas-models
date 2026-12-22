"""Gas models for compressible flow calculations.

Currently implemented:
    - PerfectGas: calorically perfect gas (constant gamma, r_gas)
    - ParkAir: high-temperature air with vibrational excitation
    - EquilibriumAir: equilibrium air with dissociation effects

Model selection guide:
    - T < 800 K: PerfectGas (simplest, fastest)
    - 500 K < T < 2500 K: ParkAir (vibrational excitation)
    - 2000 K < T < 9000 K: EquilibriumAir (dissociation)
"""

# --------------------------------------------------
# load necessary modules
# --------------------------------------------------
from gas_models.thermo.equilibrium import EquilibriumAir
from gas_models.thermo.park import ParkAir
from gas_models.thermo.perfect import PerfectGas

# --------------------------------------------------
# public api
# --------------------------------------------------
__all__ = ["PerfectGas", "ParkAir", "EquilibriumAir"]
