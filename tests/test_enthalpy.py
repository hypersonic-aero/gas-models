"""
tests for the sensible enthalpy of PerfectGas and ParkAir and its inverse
"""

# --------------------------------------------------
# load necessary modules
# --------------------------------------------------

import pytest

from gas_models.constants import R_AIR
from gas_models.thermo import ParkAir, PerfectGas
from gas_models.thermo.park import THETA_VIB_N2, THETA_VIB_O2, X_N2, X_O2

# --------------------------------------------------
# tests for the enthalpy of the two models
# --------------------------------------------------


class TestEnthalpy:
    """test enthalpy and temperature_from_enthalpy"""

    def test_perfect_gas_is_cp_t(self) -> None:
        """perfect gas: h = cp T, and the inverse returns T"""
        gas = PerfectGas.air()
        cp = gas.cp(300.0, 1e5)
        assert gas.enthalpy(1234.0, 1e5) == pytest.approx(cp * 1234.0, rel=1e-14)
        assert gas.temperature_from_enthalpy(cp * 1234.0, 1e5) == pytest.approx(1234.0)

    def test_park_frozen_vibration_matches_perfect_gas(self) -> None:
        """at 200 K vibration is frozen: ParkAir and PerfectGas agree within 1e-5"""
        park = ParkAir.air()
        perfect = PerfectGas.air()
        assert park.enthalpy(200.0, 1e5) == pytest.approx(perfect.enthalpy(200.0, 1e5), rel=1e-5)

    @pytest.mark.parametrize("temp", [300.0, 800.0, 1500.0, 2500.0, 5000.0])
    def test_park_derivative_is_cp(self, temp: float) -> None:
        """dh/dT from a central difference equals cp"""
        park = ParkAir.air()
        step = 1e-3 * temp
        slope = (park.enthalpy(temp + step, 1e5) - park.enthalpy(temp - step, 1e5)) / (2.0 * step)
        assert slope == pytest.approx(park.cp(temp, 1e5), rel=1e-6)

    def test_park_classical_limit(self) -> None:
        """T >> theta_v: each oscillator gives R (T - theta_v/2), so h -> 9/2 R T - ..."""
        park = ParkAir.air()
        temp = 1.0e6
        expected = R_AIR * (
            3.5 * temp + (X_N2 + X_O2) * temp - 0.5 * (X_N2 * THETA_VIB_N2 + X_O2 * THETA_VIB_O2)
        )
        assert park.enthalpy(temp, 1e5) == pytest.approx(expected, rel=1e-6)

    @pytest.mark.parametrize("temp", [60.0, 300.0, 1000.0, 3000.0, 12000.0])
    def test_park_inverse_round_trip(self, temp: float) -> None:
        """temperature_from_enthalpy inverts enthalpy"""
        park = ParkAir.air()
        enth = park.enthalpy(temp, 1e5)
        assert park.temperature_from_enthalpy(enth, 1e5) == pytest.approx(temp, rel=1e-11)

    def test_invalid_inputs(self) -> None:
        """non-positive temperature or enthalpy raise ValueError"""
        park = ParkAir.air()
        with pytest.raises(ValueError):
            park.enthalpy(0.0, 1e5)
        with pytest.raises(ValueError):
            park.temperature_from_enthalpy(-1.0, 1e5)
        with pytest.raises(ValueError):
            PerfectGas.air().temperature_from_enthalpy(0.0, 1e5)
