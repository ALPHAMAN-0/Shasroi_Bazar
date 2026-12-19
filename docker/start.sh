#!/bin/bash
# Xvnc (memory te screen) -> openbox (window) -> run_app.py (app) -> websockify (browser e dekhay)
export DISPLAY=:1
rm -f /tmp/.X1-lock /tmp/.X11-unix/X1

# Shudhu websockify screen e jete pare; sobai ek screen share kore, tai clipboard off
Xvnc "$DISPLAY" -geometry "${SCREEN_SIZE:-1240x800}" -depth 24 -dpi 96 \
    -localhost -rfbport 5900 -SecurityTypes None -AlwaysShared \
    -AcceptSetDesktopSize=0 -SendCutText=0 -AcceptCutText=0 &
screen=$!

until [ -S /tmp/.X11-unix/X1 ]; do
    kill -0 "$screen" 2>/dev/null || { echo "The virtual screen did not start."; exit 1; }
    sleep 0.1
done

openbox --config-file /opt/web/openbox.xml &

while true; do
    python /opt/web/run_app.py
    echo "The app closed. Starting it again."
    sleep 1
done &

websockify --web /usr/share/novnc --file-only --heartbeat 30 \
    "0.0.0.0:${PORT:-7860}" 127.0.0.1:5900 &
web=$!

# Screen ba web page bondho hole container bondho kori, jate host abar chalay
wait -n "$screen" "$web"
exit 1
