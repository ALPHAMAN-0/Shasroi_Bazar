# Runs the Tkinter desktop app on a server and shows its window in the browser.
# The app code is not changed. See docker/README.md.
FROM python:3.13-slim-trixie

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        tk tigervnc-standalone-server openbox novnc websockify tini \
        fontconfig fonts-open-sans tzdata \
    && rm -rf /var/lib/apt/lists/*

# Jupyter is only needed for the notebook, not for the app.
COPY Shasroi_Bazar/requirements.txt /tmp/requirements.txt
RUN grep -v '^jupyter' /tmp/requirements.txt > /tmp/app-requirements.txt \
    && pip install --no-cache-dir -r /tmp/app-requirements.txt

RUN useradd --create-home --uid 1000 bazar && install -d -m 1777 /tmp/.X11-unix

COPY docker/fonts.conf /etc/fonts/conf.d/30-segoe-ui.conf
COPY docker/index.html /usr/share/novnc/index.html
COPY docker/openbox.xml docker/start.sh /opt/web/
COPY --chown=bazar:bazar Shasroi_Bazar /app

USER bazar
WORKDIR /app
ENV HOME=/home/bazar TZ=Asia/Dhaka PYTHONUNBUFFERED=1 PORT=7860
# One maths thread: on a small server, more threads fight over the CPU and the first price
# check takes over a minute instead of a few seconds.
ENV OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1

# Build the caches now, so the first price check on the website is faster.
RUN fc-cache -f && python -m compileall -q . && python -c "import online_analysis"

EXPOSE 7860
ENTRYPOINT ["tini", "-g", "--", "bash", "/opt/web/start.sh"]
