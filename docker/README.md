# Running the desktop app as a website

The app is a Tkinter desktop app. These files run it on a server and show its window in the
browser. **No Python file of the app is changed.**

```text
browser  <-- web page (noVNC) -->  websockify  <-->  Xvnc (virtual screen)  <--  main.py
```

| File | What it does |
|------|--------------|
| `../Dockerfile` | installs Python, Tkinter, the libraries and the screen tools |
| `../.dockerignore` | keeps the notebook, tests, figures and raw data out of the image |
| `start.sh` | starts the virtual screen, the app and the web page |
| `index.html` | the page visitors open |
| `openbox.xml` | makes the app fill the screen, with no desktop menus or shortcuts |
| `fonts.conf` | uses Open Sans in place of Segoe UI |

## Run it on your computer

```bash
docker build -t shasroi-bazar-demo .
docker run --rm -p 127.0.0.1:7860:7860 shasroi-bazar-demo
```

Open <http://127.0.0.1:7860>. The host can choose another port with the `PORT` variable.

## Good to know

- All visitors share **one window**. They see each other's clicks and saved prices.
- Anyone with the link can use it. There is no login.
- Saved prices, the basket and reports go back to the original files when the container is
  created again.
- The host must run Docker containers and allow WebSockets.
