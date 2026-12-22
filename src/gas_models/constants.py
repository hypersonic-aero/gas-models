"""
Gas constants of air adopted by the U.S. Standard Atmosphere, 1976.

Every value is copied from the report (NOAA-S/T 76-1562); the printed page is
given in the comment above it. Code that needs the gas constant of air takes it
from here, the gas models of this package and the atmosphere models built on
them alike, so both use one set of numbers.
"""

# --------------------------------------------------
# gas constants
# --------------------------------------------------

# universal gas constant R* [J/(kmol K)]: table 2, p. 2; text p. 3 (the value of
# the 1962 Standard, kept for consistency with it)
R_STAR = 8.31432e3

# sea-level mean molecular weight of dry air M0 [kg/kmol]: eq (21), p. 9
M0_AIR = 28.9644

# specific gas constant of air R*/M0 [J/(kg K)] (= 287.0531), as used in the
# report's density equation (42), p. 15
R_AIR = R_STAR / M0_AIR
