"""Small helpers shared by the notebooks."""
import astropy.units as u
import h5py
import matplotlib.pyplot as plt
import numpy as np
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.io import fits


def show_images(*names, vmin=-3, vmax=15, size=5):
    """Show FITS images side by side, each scaled on its own robust rms."""
    fig, axs = plt.subplots(1, len(names), figsize=(size * len(names), size), squeeze=False)
    for ax, name in zip(axs[0], names):
        img = fits.getdata(name).squeeze()
        rms = 1.4826 * np.nanmedian(np.abs(img - np.nanmedian(img)))
        ax.imshow(img, origin='lower', cmap='gray_r', vmin=vmin * rms, vmax=vmax * rms)
        ax.set_title(f'{name.split("/")[-1]}\nrms {rms * 1e3:.0f} mJy/beam', fontsize=10)
        ax.set_xticks([])
        ax.set_yticks([])
    fig.tight_layout()


def local_east_north(xyz):
    """East and north offsets (m) of geocentric positions from their mean."""
    centre = EarthLocation.from_geocentric(*xyz.mean(axis=0), unit='m')
    lon, lat = centre.lon.rad, centre.lat.rad
    dx, dy, dz = (xyz - xyz.mean(axis=0)).T
    east = -np.sin(lon) * dx + np.cos(lon) * dy
    north = -np.sin(lat) * np.cos(lon) * dx - np.sin(lat) * np.sin(lon) * dy + np.cos(lat) * dz
    return east, north


def read_solutions(h5parm, soltab):
    """Values of a solution table and its axes, e.g. read_solutions('di.h5', 'amplitude000')."""
    with h5py.File(h5parm, 'r') as f:
        tab = f['sol000'][soltab]
        values = tab['val'][:]
        axes = {name: tab[name][:] for name in tab['val'].attrs['AXES'].decode().split(',')}
    for name in ('ant', 'dir', 'pol'):
        if name in axes:
            axes[name] = axes[name].astype(str)
    return values, axes


def beam_vs_time(coords, times, pointing, freq_mhz=67.5):
    """Beam towards COORDS relative to the POINTING direction at each of TIMES, averaged over
    polarisations and mini-arrays: array (n_times, n_coords)."""
    from astropy.coordinates import concatenate
    from nenucal.skymodel import compute_beam, miniarray_rotations
    from nenupy.instru import Polarization

    targets = concatenate([coords, pointing])
    mas, counts = miniarray_rotations()   # mini-arrays sharing a rotation have the same beam
    beam = 0
    for ma, count in zip(mas, counts):
        b = compute_beam(ma, np.array([freq_mhz]), times, targets, pointing,
                         [Polarization.NW, Polarization.NE]).value.compute().mean(axis=(1, 2))
        beam = beam + count * b[:, :-1] / b[:, -1:]
    return beam / counts.sum()


def sky_coords(sky_model):
    """SkyCoord of the components of an lsmtool sky model."""
    return SkyCoord(sky_model.getColValues('Ra') * u.deg, sky_model.getColValues('Dec') * u.deg)
