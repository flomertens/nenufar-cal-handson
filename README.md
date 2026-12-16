# NenuFAR calibration hands-on

A Jupyter notebook on antenna-based calibration with 4 hours of a NenuFAR observation of the
NT04 field (2025-02-26, 66–69 MHz):

1. **The data**: the measurement set, the array, the uv coverage, the visibilities of one
   baseline, data quality statistics and a dirty image.
2. **From a catalogue to an apparent sky model**: the primary beam of the mini-arrays.
3. **Antenna-based calibration**: solving for the gains with DP3, the calibration table,
   applying it and imaging with WSClean.
4. **The A-team**: solving towards Cas A and Tau A, comparing their gains with the simulated
   beam, and subtracting them.

The notebook is `notebooks/nenufar_calibration.ipynb`. It runs in a container that has all the
tools (DP3, WSClean, nenucal, nenupy, aoquality), so nothing has to be installed. Choose one of
the ways below.

## What you need

| | GitHub Codespaces | On your computer |
|---|---|---|
| Install | nothing, a web browser and a GitHub account | Docker, or Singularity / Apptainer |
| Disk | included | about 10 GB free: image 1.8 GB, data 1.8 GB growing to 6.5 GB |
| CPU, memory | 4 cores, 16 GB (chosen automatically) | 4 cores and 16 GB recommended |

The whole notebook takes about 20 minutes to run on 4 cores; the longest steps are the
calibration solves (2 and 5 minutes).

## Option 1: GitHub Codespaces (recommended)

1. On the repository page, click **Code → Codespaces → Create codespace on main**.
2. Wait a few minutes: the container starts and downloads the observation into `data/`. The
   download is done when the terminal shows `data/obs.MS ready`.
3. Open `notebooks/nenufar_calibration.ipynb`, click **Select Kernel → Python Environments** and
   choose the Python of the container (`/usr/bin/python3`).

When you are done, stop the codespace (**Code → Codespaces → … → Stop codespace**): a running
4-core codespace uses 4 of the 120 core-hours that a free GitHub account gets each month.
Delete it when you no longer need it.

## Option 2: Docker

Get the repository, download the data (1.1 GB, only Python 3 needed), and start
JupyterLab in the container:

    git clone https://github.com/flomertens/nenufar-cal-handson.git
    cd nenufar-cal-handson
    python3 fetch_data.py
    docker run --rm -it -p 8888:8888 -v $PWD:/home/user/course -w /home/user/course \
        ghcr.io/flomertens/nenufar-cal-handson:2026.12 jupyter lab --ip 0.0.0.0

Open the `http://127.0.0.1:8888/lab?token=...` link printed in the terminal.

* On Linux, if your user id (`id -u`) is not 1000, the container cannot write in the
  repository: add `--user $(id -u):$(id -g) -e HOME=/tmp` after `docker run`.
* The image is built for x86-64. On a Mac with an Apple processor it runs under emulation and is
  much slower: prefer Codespaces.

**With VS Code**: install the Dev Containers extension, open the repository folder and click
**Reopen in Container**. VS Code then uses the same container as Codespaces and downloads the
data the first time.

## Option 3: Singularity or Apptainer

For clusters and machines without Docker (replace `singularity` by `apptainer` if needed):

    git clone https://github.com/flomertens/nenufar-cal-handson.git
    cd nenufar-cal-handson
    python3 fetch_data.py
    singularity pull nenufar-cal-handson.sif oras://ghcr.io/flomertens/nenufar-cal-handson:2026.12-sif
    singularity exec --cleanenv --env PYTHONNOUSERSITE=1 nenufar-cal-handson.sif jupyter lab

The image is 0.5 GB. The two options of `singularity exec` keep the Python packages of your own
account out of the container. On a remote machine, forward the port first: `ssh -L 8888:localhost:8888 machine`.

## Running the notebook

* Run the cells in order, from the top: each part uses the results of the previous ones.
* The commands and their output appear in the notebook. A cell that runs DP3 or WSClean shows
  `[*]` until the command is done.
* The parameters are at the top of the cells, one per line: change them and run the cell again.
* Images, calibration tables and sky models go to `notebooks/work/`. Calibrated data go to new
  columns of the measurement set `data/obs.MS`.

## Troubleshooting

* **`FileNotFoundError: ... 'DP3'`** (or `wsclean`): the notebook does not run in the container.
  In VS Code, select the Python of the container as kernel; locally, start Jupyter with one of
  the commands above, not with your own Jupyter.
* **`No module named 'utils'`** or `../data/obs.MS` not found: Jupyter was started outside the
  repository. Start it from the repository folder.
* **A DP3 cell never finishes**, or an error about a table lock: another notebook or Python
  session has the measurement set open. Close it (or restart its kernel) and run the cell again.
* **The catalogue server cannot be reached**: the notebook then uses the copy of the catalogue in
  `models/`, nothing to do.
* **No space left on device**: each calibrated column adds 1.2 GB to the measurement set.
* **Start again from scratch**: delete `notebooks/work/` and `data/`, then run
  `python3 fetch_data.py` again.

## The data

`data/obs.MS`: NT04 field (RA 7h20m, Dec +35°), 2025-02-26 18:20–22:20 UTC, 74 mini-arrays,
16 channels of 183 kHz from 66.0 to 68.9 MHz, 16-s time steps. The data are flagged and
corrected for the bandpass. `fetch_data.py` downloads them from the `data-v1` release of this
repository.

`models/`: the A-team model, a NenuFAR model of the NT04 field and a copy of the LCS165
catalogue around the field.

## Building the image

`docker/Dockerfile` adds JupyterLab, nenucal and aoquality to `kariukic/lftools_pspipe:20260917`
(DP3 6.6, WSClean 3.7, AOFlagger 3.5, casacore):

    docker build -t ghcr.io/flomertens/nenufar-cal-handson:2026.12 docker
    docker push ghcr.io/flomertens/nenufar-cal-handson:2026.12

The Singularity image is built from it and pushed to the same package:

    singularity build nenufar-cal-handson.sif docker-daemon://ghcr.io/flomertens/nenufar-cal-handson:2026.12
    singularity push nenufar-cal-handson.sif oras://ghcr.io/flomertens/nenufar-cal-handson:2026.12-sif
