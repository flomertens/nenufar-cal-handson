FROM kariukic/lftools_pspipe:20260917
LABEL org.opencontainers.image.source=https://github.com/flomertens/nenufar-cal-handson

# Keep the compiled scientific packages of the base image; pip adds the rest
RUN pip3 list --format=freeze | grep -iE '^(numpy|scipy|h5py|python-casacore|astropy|tables)==' > /tmp/pins.txt \
    && pip3 install --no-cache-dir -c /tmp/pins.txt jupyterlab ipykernel nenucal 'aoquality>=0.6.3' \
    && rm /tmp/pins.txt

RUN useradd -m -u 1000 -s /bin/bash user
USER user
WORKDIR /home/user
