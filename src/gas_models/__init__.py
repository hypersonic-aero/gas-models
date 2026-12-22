"""Thermodynamic and transport models for gases."""

from importlib.metadata import PackageNotFoundError, version

# read installed package metadata when available
try:
    __version__ = version("gas-models")
except PackageNotFoundError:
    # default for source-tree execution where package metadata is absent
    __version__ = "0+unknown"
