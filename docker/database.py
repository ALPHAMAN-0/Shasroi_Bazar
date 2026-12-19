"""Website er data PostgreSQL (Neon) e rakha, jate server restart holeo thake."""

import os
from contextlib import contextmanager

from manager import BazarManager
from models import PriceRecord
from validators import BazarError

TABLES = """
CREATE TABLE my_prices (
    record_id  TEXT PRIMARY KEY,
    product_id TEXT NOT NULL,
    market     TEXT NOT NULL,
    date       DATE NOT NULL,
    price      DOUBLE PRECISION NOT NULL
);
CREATE TABLE basket_items (product_id TEXT PRIMARY KEY, quantity DOUBLE PRECISION NOT NULL);
CREATE TABLE reference_prices (product_id TEXT PRIMARY KEY, price DOUBLE PRECISION NOT NULL);
CREATE TABLE settings (name TEXT PRIMARY KEY, value DOUBLE PRECISION NOT NULL);
"""
NOT_CONNECTED = ("The database did not answer. The app works, but new prices are kept only "
                 "until the website restarts.")
NOT_SAVED = ("The database did not answer, so this change is not saved yet. "
             "It will be saved with your next change.")


def database_url() -> str:
    """Link ta environment theke ashe; code ba git e kokhono na."""
    return os.environ.get("DATABASE_URL", "").strip()


@contextmanager
def connection():
    """Ekta kaj er connection: thik hole commit, error hole rollback."""
    import psycopg

    try:
        with psycopg.connect(database_url(), connect_timeout=15,
                             prepare_threshold=None) as conn:
            yield conn
    except psycopg.Error as error:
        # Bhul link er error e password thakte pare, tai shudhu connection er error log kori
        detail = error if isinstance(error, psycopg.OperationalError) else "check DATABASE_URL"
        print(f"Database problem: {type(error).__name__}: {detail}", flush=True)
        raise BazarError(NOT_SAVED) from error


def replace_rows(conn, table: str, rows: list) -> None:
    """Table er purano row muche notun row likhi (ek transaction e)."""
    conn.execute(f"DELETE FROM {table}")
    if rows:
        marks = ", ".join(["%s"] * len(rows[0]))
        conn.cursor().executemany(f"INSERT INTO {table} VALUES ({marks})", rows)


class DatabaseManager(BazarManager):
    """BazarManager er moto, kintu save kore database e."""

    connected = False

    def load_all(self) -> None:
        super().load_all()
        if not database_url():
            print("No DATABASE_URL: new prices are kept only until the website restarts.",
                  flush=True)
            return
        try:
            with connection() as conn:
                if conn.execute("SELECT to_regclass('settings')").fetchone()[0] is None:
                    conn.execute(TABLES)           # prothom bar: file er data diye shuru
                    self.write_prices(conn)
                    self.write_products(conn)
                    self.write_basket(conn)
                self.read_all(conn)
        except BazarError:
            self.problems.append(NOT_CONNECTED)
            return
        self.connected = True
        print(f"Database connected: {len(self.my_records)} saved prices.", flush=True)

    def read_all(self, conn) -> None:
        prices = conn.execute("SELECT record_id, product_id, market, date::text, price "
                              "FROM my_prices ORDER BY record_id").fetchall()
        references = dict(conn.execute("SELECT product_id, price FROM reference_prices"))
        items = dict(conn.execute("SELECT product_id, quantity FROM basket_items"))
        budget = conn.execute("SELECT value FROM settings WHERE name = 'budget'").fetchone()

        self.my_records = [PriceRecord(*row) for row in prices if row[1] in self.products]
        for product in self.products.values():
            product.reference_price = references.get(product.product_id)
        self.basket = {"budget": budget[0] if budget else 0.0, "items": items}

    def write_prices(self, conn) -> None:
        replace_rows(conn, "my_prices", [record.to_row() for record in self.my_records])

    def write_products(self, conn) -> None:
        replace_rows(conn, "reference_prices",
                     [(p.product_id, p.reference_price) for p in self.products.values()
                      if p.reference_price is not None])

    def write_basket(self, conn) -> None:
        replace_rows(conn, "basket_items", list(self.basket["items"].items()))
        replace_rows(conn, "settings", [("budget", self.basket["budget"])])

    def save_my_prices(self) -> None:
        if not self.connected:
            return super().save_my_prices()
        with connection() as conn:
            self.write_prices(conn)

    def save_products(self) -> None:
        if not self.connected:
            return super().save_products()
        with connection() as conn:
            self.write_products(conn)

    def save_basket(self) -> None:
        if not self.connected:
            return super().save_basket()
        with connection() as conn:
            self.write_basket(conn)
