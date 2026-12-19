# Running the desktop app as a website

The app is a Tkinter desktop app. These files run it on a server and show its window in the
browser. **No Python file in `Shasroi_Bazar/` is changed.**

```text
browser <-> web page (noVNC) <-> websockify <-> Xvnc (virtual screen) <-> run_app.py (the app)
                                                                              |
                                                                     Neon (PostgreSQL)
```

| File | What it does |
|------|--------------|
| `../Dockerfile` | installs Python, Tkinter, the libraries and the screen tools, and trains the price model once |
| `../render.yaml` | the settings for Render (free plan, Singapore) |
| `../.dockerignore` | keeps the notebook, tests, figures, photos and raw data out of the image |
| `start.sh` | starts the virtual screen, the app and the web page |
| `run_app.py` | opens the app with the database and the trained model |
| `database.py` | `DatabaseManager`: the app's `BazarManager`, but saving in PostgreSQL |
| `test_database.py` | tests for `database.py` |
| `index.html` | the page visitors open |
| `openbox.xml` | makes the app fill the screen, with no desktop menus or shortcuts |
| `fonts.conf` | uses Open Sans in place of Segoe UI |

## Put it online (Neon + Render, both free)

1. On [Neon](https://neon.com), create a project in **AWS Asia Pacific (Singapore)**. Click
   **Connect** and copy the connection string. It starts with `postgresql://`.
2. On [Render](https://render.com), choose **New > Blueprint** and pick this repository.
3. Render asks for `DATABASE_URL`. Paste the Neon connection string there and deploy.

The connection string contains a password. **Never put it in Git**, an issue or a chat.

The tables are made on the first start, filled with the prices and basket from
`Shasroi_Bazar/data/`:

| Table | What it keeps |
|-------|---------------|
| `my_prices` | the prices added in the app |
| `basket_items` | the shopping list |
| `settings` | the weekly budget |
| `reference_prices` | the reference price of each product |

## Run it on your computer

```bash
docker build -t shasroi-bazar-demo .
docker run --rm -p 127.0.0.1:7860:7860 shasroi-bazar-demo
```

Open <http://127.0.0.1:7860>. Without `DATABASE_URL` the app works, but new prices are lost when
the container is removed.

To run the database tests, point them at an **empty test database** (they delete its tables):

```bash
pip install -r Shasroi_Bazar/requirements.txt -r docker/requirements.txt
TEST_DATABASE_URL="postgresql://..." python docker/test_database.py
```

## Good to know

- All visitors share **one window** and the same saved data. There is no login, so anyone with
  the link can add, edit or delete prices.
- On Render's free plan the website sleeps after 15 minutes without visitors, and opening it
  again takes a minute or two.
- If the database does not answer, the app still opens and shows a warning.
- Reports made with **Save report** stay on the server and are lost when it restarts.
