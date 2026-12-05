FROM leor_tools:20251208
LABEL org.opencontainers.image.source=https://github.com/flomertens/nenufar-cal-handson

# Keep the compiled scientific packages of the base image; pip adds the rest
RUN pip3 list --format=freeze | grep -iE '^(numpy|scipy|h5py|python-casacore|astropy|tables)==' > /tmp/pins.txt \
    && pip3 install --no-cache-dir -c /tmp/pins.txt jupyterlab ipykernel nenucal \
    && rm /tmp/pins.txt

RUN useradd -m -u 1000 -s /bin/bash student
USER student
WORKDIR /home/student
