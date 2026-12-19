# Tkinter app server e chalai, window browser e dekhai (app er code same; docker/README.md dekho)
FROM python:3.13-slim-trixie

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        tk tigervnc-standalone-server openbox novnc websockify tini \
        fontconfig fonts-open-sans tzdata \
    && rm -rf /var/lib/apt/lists/*

# Jupyter shudhu notebook er jonno, app e lage na
COPY Shasroi_Bazar/requirements.txt /tmp/requirements.txt
COPY docker/requirements.txt /tmp/web-requirements.txt
RUN grep -v '^jupyter' /tmp/requirements.txt > /tmp/app-requirements.txt \
    && pip install --no-cache-dir -r /tmp/app-requirements.txt -r /tmp/web-requirements.txt

RUN useradd --create-home --uid 1000 bazar && install -d -m 1777 /tmp/.X11-unix

COPY docker/fonts.conf /etc/fonts/conf.d/30-segoe-ui.conf
COPY docker/index.html /usr/share/novnc/index.html
COPY docker/openbox.xml docker/start.sh docker/database.py docker/run_app.py /opt/web/
COPY --chown=bazar:bazar Shasroi_Bazar /app

USER bazar
WORKDIR /app
ENV HOME=/home/bazar TZ=Asia/Dhaka PYTHONPATH=/app PYTHONUNBUFFERED=1 PORT=7860
# Ekta maths thread: choto server e beshi thread hole prothom dam check onek slow hoy
ENV OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1

# Cache ar dam er model ekhoni banai, jate website e train korte na hoy
RUN fc-cache -f && python -m compileall -q . && python /opt/web/run_app.py --train

EXPOSE 7860
ENTRYPOINT ["tini", "-g", "--", "bash", "/opt/web/start.sh"]
