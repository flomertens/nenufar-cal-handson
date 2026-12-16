"""Small helpers shared by the notebooks."""
import astropy.units as u
import numpy as np
from astropy.coordinates import EarthLocation, SkyCoord


def local_east_north(xyz):
    """East and north offsets (m) of geocentric positions from their mean."""
    centre = EarthLocation.from_geocentric(*xyz.mean(axis=0), unit='m')
    lon, lat = centre.lon.rad, centre.lat.rad
    dx, dy, dz = (xyz - xyz.mean(axis=0)).T
    east = -np.sin(lon) * dx + np.cos(lon) * dy
    north = -np.sin(lat) * np.cos(lon) * dx - np.sin(lat) * np.sin(lon) * dy + np.cos(lat) * dz
    return east, north


def sky_coords(sky_model):
    """SkyCoord of the components of an lsmtool sky model."""
    return SkyCoord(sky_model.getColValues('Ra') * u.deg, sky_model.getColValues('Dec') * u.deg)
