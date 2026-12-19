#!/bin/bash
# 1. Xvnc       a screen that exists only in memory
# 2. openbox    shows windows and dialogs on that screen
# 3. main.py    the unchanged Tkinter app (started again if it closes)
# 4. websockify the web page that shows the screen in a browser
export DISPLAY=:1
rm -f /tmp/.X1-lock /tmp/.X11-unix/X1

# Only websockify, inside this container, can reach the screen directly.
# The clipboard is off because all visitors share one screen.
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
    python main.py
    echo "The app closed. Starting it again."
    sleep 1
done &

websockify --web /usr/share/novnc --file-only --heartbeat 30 \
    "0.0.0.0:${PORT:-7860}" 127.0.0.1:5900 &
web=$!

# If the screen or the web page stops, stop the container so the host restarts it.
wait -n "$screen" "$web"
exit 1
