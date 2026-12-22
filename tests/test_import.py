"""Import test for the gas_models package."""

import gas_models


def test_import():
    """The package imports and exposes a version string."""
    # check
    assert isinstance(gas_models.__version__, str)
