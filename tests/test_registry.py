"""
tests for the gas registry (gas name -> thermo model, transport model)
"""

# --------------------------------------------------
# load necessary modules
# --------------------------------------------------

import pytest

from gas_models.registry import available_gases, get_gas
from gas_models.thermo import PerfectGas
from gas_models.transport import Sutherland

# --------------------------------------------------
# tests for get_gas and available_gases
# --------------------------------------------------


class TestGasRegistry:
    """test get_gas and available_gases"""

    def test_air(self) -> None:
        """air resolves to the perfect-gas air model and Sutherland's law for air"""
        gas, transport = get_gas("air")
        assert gas == PerfectGas.air()
        assert transport == Sutherland.air()

    @pytest.mark.parametrize("name", ["nitrogen", "n2", "N2", "Nitrogen"])
    def test_nitrogen_names(self, name: str) -> None:
        """nitrogen resolves by name and alias, case-insensitive"""
        gas, transport = get_gas(name)
        assert gas == PerfectGas.nitrogen()
        assert transport == Sutherland.nitrogen()

    def test_unknown_gas_raises(self) -> None:
        """an unknown name raises ValueError that lists the available names"""
        with pytest.raises(ValueError, match="Unknown gas 'argon'.*'air'"):
            get_gas("argon")

    def test_available_gases(self) -> None:
        """available_gases lists every name get_gas accepts, sorted"""
        names = available_gases()
        assert names == ["air", "n2", "nitrogen"]
        for name in names:
            get_gas(name)
