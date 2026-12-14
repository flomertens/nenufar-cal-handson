# NenuFAR calibration hands-on

Three notebooks on antenna-based calibration with a 4-h NenuFAR observation (66–69 MHz):

1. `01_data_and_sky_model.ipynb`: the measurement set, the array, a dirty image, and the
   translation of a catalog sky model into an apparent one (the primary beam).
2. `02_di_calibration.ipynb`: direction-independent gain calibration, the solution table,
   applying it and imaging.
3. `03_ateam.ipynb`: solving towards Cas A and Tau A, comparing their gains with the beam,
   and subtracting them.

## Start

Click **Code → Codespaces → Create codespace on main**. The machine starts with all tools
installed and downloads the observation (about 2 GB) into `data/`. Open the notebooks from
`notebooks/` and select the Python kernel.

Locally, get the data, then start JupyterLab from the course image with Docker:

    python3 fetch_data.py
    docker run --rm -it -p 8888:8888 -v $PWD:/home/user/course -w /home/user/course \
        ghcr.io/flomertens/nenufar-cal-handson:2026.12 jupyter lab --ip 0.0.0.0

or with Singularity or Apptainer (same commands with `apptainer`):

    python3 fetch_data.py
    singularity pull nenufar-cal-handson.sif docker://ghcr.io/flomertens/nenufar-cal-handson:2026.12
    singularity exec --cleanenv --env PYTHONNOUSERSITE=1 nenufar-cal-handson.sif jupyter lab

## Image

`docker/Dockerfile` adds JupyterLab and nenucal to `leor_tools:20251208`, the Docker import
of the `leor_tools_20251208.sif` Singularity image (DP3, WSClean, casacore):

    singularity build --sandbox leor_sandbox leor_tools_20251208.sif
    tar --numeric-owner --owner=0 --group=0 --exclude=./.singularity.d -C leor_sandbox -c . \
        | docker import - leor_tools:20251208
    docker build -t ghcr.io/flomertens/nenufar-cal-handson:2026.12 docker
