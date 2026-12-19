import queue
import textwrap
import threading
import tkinter as tk
from datetime import date
from tkinter import messagebox, simpledialog, ttk

from PIL import ImageTk

import config
import online_photos
import theme
from manager import BazarManager
from online_manager import OnlinePrices
from validators import BazarError

ALL_PRODUCTS = "All products"
ONLINE_ROWS_SHOWN = 400
PHOTO_WIDTH = 200                 # the photo box: wide enough for a 2-line name
PHOTO_HEIGHT = 125                # and low enough to fit next to the 7-row table
PHOTO_POLL_MS = 100
PHOTO_HINT = "Click a product to see its photo."
WINDOW_WIDTH = 1180
WINDOW_HEIGHT = 760
TASKBAR_ROOM = 100
ALERT_MEANINGS = (("Spike", "both rules are true"),
                  ("Watch", "one rule is true"),
                  ("Normal", "no rule is true"))


def make_table(parent, columns: list, height: int = 10) -> ttk.Treeview:
    frame = ttk.Frame(parent)
    frame.pack(fill="both", expand=True, pady=(6, 0))

    table = ttk.Treeview(frame, columns=[c[0] for c in columns], show="headings",
                         height=height, selectmode="browse")
    factor = theme.screen_factor(parent)
    for key, heading, width in columns:
        table.heading(key, text=heading, anchor="w")
        table.column(key, width=int(width * factor), anchor="w")

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=scrollbar.set)
    table.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    for level, colour in theme.LEVEL_COLOURS.items():
        table.tag_configure(level, foreground=colour)
    table.tag_configure("odd", background=theme.ROW_ALT)
    return table


def add_row(table: ttk.Treeview, index: int, values: tuple,
            row_id: str | None = None, level: str = "Normal") -> None:
    stripe = "odd" if index % 2 else "even"
    table.insert("", "end", iid=row_id, values=values, tags=(level, stripe))


def clear_table(table: ttk.Treeview) -> None:
    for row in table.get_children():
        table.delete(row)


def selected_id(table: ttk.Treeview) -> str | None:
    selection = table.selection()
    return selection[0] if selection else None


def money(value) -> str:
    return "-" if value is None else f"{value:.2f}"


def soft_panel(parent) -> tk.Frame:
    return tk.Frame(parent, bg=theme.SOFT, highlightthickness=1,
                    highlightbackground=theme.BORDER, padx=20, pady=16)


def panel_title(parent, text: str) -> None:
    tk.Label(parent, text=text.upper(), bg=theme.SOFT, fg=theme.MUTED,
             font=theme.SMALL_BOLD).pack(anchor="w")


def panel_line(parent) -> None:
    tk.Frame(parent, bg=theme.BORDER, height=1).pack(fill="x", pady=14)


class SummaryCard(tk.Frame):
    def __init__(self, parent, title: str):
        super().__init__(parent, bg=theme.CARD, highlightthickness=1,
                         highlightbackground=theme.BORDER, padx=14, pady=6)
        tk.Label(self, text=title.upper(), bg=theme.CARD, fg=theme.MUTED,
                 font=theme.SMALL_BOLD, anchor="w").pack(fill="x")
        self.value = tk.Label(self, text="-", bg=theme.CARD, fg=theme.TEXT,
                              font=theme.BIG, anchor="w")
        self.value.pack(fill="x")
        self.note = tk.Label(self, text="", bg=theme.CARD, fg=theme.MUTED,
                             font=theme.SMALL, anchor="w")
        self.note.pack(fill="x")

    def show(self, value: str, note: str, colour: str = theme.TEXT) -> None:
        self.value.config(text=value, fg=colour)
        self.note.config(text=note)


class BazarApp(tk.Tk):
    def __init__(self, manager: BazarManager | None = None, online: OnlinePrices | None = None):
        super().__init__()
        self.manager = manager or BazarManager()
        self.online = online or OnlinePrices()
        self.product_labels = self.manager.product_labels()

        self.title("BazarWatch BD - Food Price Tracker")
        self.fit_to_screen()
        theme.apply_theme(self)

        self.build_header()
        self.build_summary_cards()

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=16, pady=(0, 12))
        self.add_tab = ttk.Frame(notebook, padding=16)
        self.records_tab = ttk.Frame(notebook, padding=14)
        self.stats_tab = ttk.Frame(notebook, padding=14)
        self.basket_tab = ttk.Frame(notebook, padding=14)
        self.online_tab = OnlineTab(notebook, self)
        notebook.add(self.add_tab, text="Add Price")
        notebook.add(self.records_tab, text="Records")
        notebook.add(self.stats_tab, text="Statistics")
        notebook.add(self.basket_tab, text="My Basket")
        notebook.add(self.online_tab, text="Online Shops")

        self.build_add_tab()
        self.build_records_tab()
        self.build_stats_tab()
        self.build_basket_tab()
        self.refresh_all()

        if self.manager.problems:
            messagebox.showwarning("Data problems", "\n".join(self.manager.problems))

    def fit_to_screen(self) -> None:
        factor = theme.screen_factor(self)
        width = min(int(WINDOW_WIDTH * factor), self.winfo_screenwidth() - 40)
        height = min(int(WINDOW_HEIGHT * factor), self.winfo_screenheight() - TASKBAR_ROOM)
        self.geometry(f"{width}x{height}+20+10")
        self.minsize(int(900 * factor), int(560 * factor))

    def report_callback_exception(self, exc_type, exc_value, exc_traceback):
        messagebox.showerror("Unexpected error",
                             f"Something went wrong: {exc_value}\nThe app is still running.")

    def refresh_all(self) -> None:
        self.refresh_summary()
        self.refresh_records()
        self.refresh_stats()
        self.refresh_basket()

    def build_header(self) -> None:
        header = tk.Frame(self, bg=theme.PRIMARY, padx=20, pady=8)
        header.pack(fill="x")
        tk.Label(header, text="BazarWatch BD", bg=theme.PRIMARY, fg="white",
                 font=theme.HEADER).pack(side="left")
        tk.Label(header, text="Food prices around Dhaka - WFP markets, 4 online shops and your own",
                 bg=theme.PRIMARY, fg=theme.HEADER_NOTE, font=theme.NORMAL).pack(
            side="left", padx=(14, 0), pady=(5, 0))
        tk.Label(header, text=f"Today: {date.today().isoformat()}", bg=theme.PRIMARY,
                 fg=theme.HEADER_NOTE, font=theme.NORMAL).pack(side="right", pady=(5, 0))

    def build_summary_cards(self) -> None:
        row = tk.Frame(self, bg=theme.BACKGROUND, padx=16, pady=10)
        row.pack(fill="x")
        self.prices_card = SummaryCard(row, "Prices saved")
        self.alerts_card = SummaryCard(row, "Unusual prices")
        self.basket_card = SummaryCard(row, "Basket (split plan)")
        self.budget_card = SummaryCard(row, "Weekly budget")

        cards = (self.prices_card, self.alerts_card, self.basket_card, self.budget_card)
        for column, card in enumerate(cards):
            card.grid(row=0, column=column, sticky="nsew", padx=(0 if column == 0 else 12, 0))
            row.columnconfigure(column, weight=1, uniform="cards")

    def refresh_summary(self) -> None:
        manager = self.manager
        dataset, mine = len(manager.dataset_records), len(manager.my_records)
        self.prices_card.show(str(dataset + mine), f"{dataset} from WFP + {mine} yours")

        counts = manager.alert_counts()
        self.alerts_card.show(
            f"{counts['Spike']} Spike",
            f"{counts['Watch']} Watch (last {config.RECENT_DAYS} days)",
            theme.RED if counts["Spike"] else theme.TEXT)

        plan = manager.basket_plan()
        if plan["best_market"]:
            note = f"Best market: {plan['best_market']}"
        else:
            note = "No market has every item"
        self.basket_card.show(f"Tk {plan['split_total']:.2f}", note)

        status = plan["status"][0]
        if status == "No budget":
            self.budget_card.show("-", "Set a weekly budget in My Basket", theme.MUTED)
        else:
            self.budget_card.show(f"{plan['budget_percent']:.0f}% used",
                                  f"{status} (Tk {manager.basket['budget']:g})",
                                  theme.STATUS_COLOURS[status])

    def build_add_tab(self) -> None:
        tab = self.add_tab
        tab.columnconfigure(1, weight=1)
        tab.rowconfigure(0, weight=1)

        form = ttk.Frame(tab)
        form.grid(row=0, column=0, sticky="nw")
        ttk.Label(form, text="Add a price you paid", style="Title.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w")
        ttk.Label(form, text="Choose the product and the market, then type the price.",
                  style="Muted.TLabel").grid(row=1, column=0, columnspan=2, sticky="w",
                                             pady=(2, 16))

        ttk.Label(form, text="Product").grid(row=2, column=0, sticky="w", pady=6)
        self.add_product = ttk.Combobox(form, values=list(self.product_labels),
                                        state="readonly", width=34)
        self.add_product.grid(row=2, column=1, sticky="w", padx=(16, 0), pady=6)
        self.add_product.bind("<<ComboboxSelected>>", lambda event: self.show_product_info())

        ttk.Label(form, text="Market").grid(row=3, column=0, sticky="w", pady=6)
        self.add_market = ttk.Combobox(form, values=config.MARKETS, state="readonly", width=34)
        self.add_market.grid(row=3, column=1, sticky="w", padx=(16, 0), pady=6)

        ttk.Label(form, text="Date (YYYY-MM-DD)").grid(row=4, column=0, sticky="w", pady=6)
        self.add_date = ttk.Entry(form, width=20)
        self.add_date.grid(row=4, column=1, sticky="w", padx=(16, 0), pady=6)

        ttk.Label(form, text="Price per unit (Tk)").grid(row=5, column=0, sticky="w", pady=6)
        self.add_price = ttk.Entry(form, width=20)
        self.add_price.grid(row=5, column=1, sticky="w", padx=(16, 0), pady=6)
        self.add_price.bind("<Return>", lambda event: self.save_price())

        self.product_info = ttk.Label(form, text="", style="Muted.TLabel")
        self.product_info.grid(row=6, column=0, columnspan=2, sticky="w", pady=(10, 16))

        buttons = ttk.Frame(form)
        buttons.grid(row=7, column=0, columnspan=2, sticky="w")
        ttk.Button(buttons, text="Save price", style="Accent.TButton",
                   command=self.save_price).pack(side="left")
        ttk.Button(buttons, text="Clear", command=self.clear_add_form).pack(side="left", padx=8)

        self.build_result_panel(tab)
        self.clear_add_form()

    def build_result_panel(self, tab) -> None:
        panel = soft_panel(tab)
        panel.grid(row=0, column=1, sticky="nsew", padx=(36, 0))

        panel_title(panel, "Result")
        self.result_label = tk.Label(panel, text="", bg=theme.SOFT, fg="white",
                                     font=theme.BADGE, padx=18, pady=4)
        self.result_label.pack(anchor="w", pady=(8, 10))
        self.result_details = tk.Label(panel, text="", bg=theme.SOFT, fg=theme.TEXT,
                                       font=theme.NORMAL, justify="left")
        self.result_details.pack(anchor="w")

        panel_line(panel)
        panel_title(panel, "How the alert works")
        tk.Label(panel, bg=theme.SOFT, fg=theme.TEXT, font=theme.NORMAL, justify="left", text=(
            "Rule 1 - z-score: far above the older prices of this product\n"
            "Rule 2 - reference: far above the official (TCB) price"
        )).pack(anchor="w", pady=(6, 8))
        for level, meaning in ALERT_MEANINGS:
            line = tk.Frame(panel, bg=theme.SOFT)
            line.pack(anchor="w", pady=2)
            tk.Label(line, text=level, width=8, bg=theme.BADGE_COLOURS[level], fg="white",
                     font=theme.SMALL_BOLD).pack(side="left")
            tk.Label(line, text=meaning, bg=theme.SOFT, fg=theme.TEXT,
                     font=theme.NORMAL).pack(side="left", padx=(10, 0))
        tk.Label(panel, bg=theme.SOFT, fg=theme.MUTED, font=theme.SMALL,
                 text="Onion, potato and green chilli change price a lot, "
                      "so they get looser limits.").pack(anchor="w", pady=(10, 0))

    def clear_add_form(self) -> None:
        if self.product_labels:
            self.add_product.current(0)
        self.add_market.current(0)
        self.add_date.delete(0, "end")
        self.add_date.insert(0, date.today().isoformat())
        self.add_price.delete(0, "end")
        self.result_label.config(text="", bg=theme.SOFT)
        self.result_details.config(text="Save a price to see if it is normal or too high.")
        self.show_product_info()

    def show_product_info(self) -> None:
        product_id = self.product_labels.get(self.add_product.get())
        if product_id is None:
            return
        product = self.manager.products[product_id]
        reference = product.reference_price
        reference_text = f"Tk {reference:.2f}" if reference else "not set"
        kind = "perishable" if product.is_perishable() else "normal"
        self.product_info.config(text=f"Unit: {product.unit}   |   "
                                      f"Reference price: {reference_text}   |   Type: {kind}")

    def save_price(self) -> None:
        product_id = self.product_labels.get(self.add_product.get())
        try:
            record = self.manager.add_price(product_id, self.add_market.get(),
                                            self.add_date.get(), self.add_price.get())
        except BazarError as error:
            messagebox.showerror("Could not save", str(error))
            return

        self.show_result(record)
        self.add_price.delete(0, "end")
        self.refresh_all()

    def show_result(self, record) -> None:
        level, z, pct = self.manager.alert_for(record)
        product = self.manager.get_product(record.product_id)
        z_limit, pct_limit = product.spike_limits()

        if z is not None:
            z_text = f"{z:.2f}   (limit {z_limit:g})"
        else:
            z_text = "not enough older prices"
        if pct is not None:
            pct_text = f"{pct:+.1f}%   (limit +{pct_limit:g}%)"
        else:
            pct_text = "reference price not set"

        self.result_label.config(text=level, bg=theme.BADGE_COLOURS[level])
        self.result_details.config(text=(
            f"Saved as {record.record_id}\n"
            f"{product.name}   |   {record.market}   |   {record.date}\n"
            f"Price: Tk {record.price:.2f} per {product.unit}\n\n"
            f"Rule 1 - z-score: {z_text}\n"
            f"Rule 2 - above reference: {pct_text}"))

    def build_records_tab(self) -> None:
        tab = self.records_tab
        top = ttk.Frame(tab)
        top.pack(fill="x")

        ttk.Label(top, text="Search").pack(side="left")
        self.search_entry = ttk.Entry(top, width=26)
        self.search_entry.pack(side="left", padx=(8, 18))
        self.search_entry.bind("<Return>", lambda event: self.refresh_records())

        ttk.Label(top, text="Product").pack(side="left")
        self.filter_product = ttk.Combobox(
            top, values=[ALL_PRODUCTS, *self.product_labels], state="readonly", width=28)
        self.filter_product.current(0)
        self.filter_product.pack(side="left", padx=(8, 18))
        self.filter_product.bind("<<ComboboxSelected>>", lambda event: self.refresh_records())

        ttk.Button(top, text="Search", style="Accent.TButton",
                   command=self.refresh_records).pack(side="left")
        ttk.Button(top, text="Show all", command=self.show_all_records).pack(side="left", padx=8)

        self.records_table = make_table(tab, [
            ("id", "ID", 70), ("product", "Product", 160), ("market", "Market", 130),
            ("date", "Date", 90), ("price", "Price (Tk)", 80), ("source", "Source", 70),
            ("level", "Level", 70), ("z", "z", 60), ("pct", "% vs ref", 80),
        ], height=14)

        bottom = ttk.Frame(tab)
        bottom.pack(fill="x", pady=(10, 0))
        ttk.Button(bottom, text="Edit selected", command=self.edit_record).pack(side="left")
        ttk.Button(bottom, text="Delete selected", style="Danger.TButton",
                   command=self.delete_record).pack(side="left", padx=8)
        self.records_count = ttk.Label(bottom, text="", style="Muted.TLabel")
        self.records_count.pack(side="left", padx=12)
        ttk.Label(bottom, style="Muted.TLabel",
                  text="Only your own prices (source 'mine') can be edited or deleted.").pack(
            side="right")

    def show_all_records(self) -> None:
        self.search_entry.delete(0, "end")
        self.filter_product.current(0)
        self.refresh_records()

    def refresh_records(self) -> None:
        product_id = self.product_labels.get(self.filter_product.get())
        records = self.manager.search(self.search_entry.get(), product_id)
        alerts = self.manager.all_alerts()

        clear_table(self.records_table)
        for index, record in enumerate(records):
            level, z, pct = alerts[record.record_id]
            add_row(self.records_table, index, row_id=record.record_id, level=level, values=(
                record.record_id,
                self.manager.product_name(record.product_id),
                record.market,
                record.date,
                f"{record.price:.2f}",
                record.source,
                level,
                f"{z:.2f}" if z is not None else "-",
                f"{pct:+.1f}%" if pct is not None else "-",
            ))
        self.records_count.config(text=f"{len(records)} records shown")

    def edit_record(self) -> None:
        record_id = selected_id(self.records_table)
        if record_id is None:
            messagebox.showinfo("Edit", "Please select a record first.")
            return
        record = self.manager.find_record(record_id)
        if not record.can_change():
            messagebox.showinfo("Edit", "Dataset prices cannot be edited. "
                                        "You can only edit your own prices.")
            return
        EditDialog(self, record)

    def delete_record(self) -> None:
        record_id = selected_id(self.records_table)
        if record_id is None:
            messagebox.showinfo("Delete", "Please select a record first.")
            return
        if not messagebox.askyesno("Delete", f"Delete record {record_id}?"):
            return
        try:
            self.manager.delete_price(record_id)
        except BazarError as error:
            messagebox.showerror("Could not delete", str(error))
            return
        self.refresh_all()

    def build_stats_tab(self) -> None:
        tab = self.stats_tab
        top = ttk.Frame(tab)
        top.pack(fill="x")
        ttk.Label(top, text="Statistics per product", style="Section.TLabel").pack(side="left")
        ttk.Label(top, text=f"cheapest market = last {config.RECENT_DAYS} days of data",
                  style="Muted.TLabel").pack(side="left", padx=10)
        ttk.Button(top, text="Save report (.txt)", style="Accent.TButton",
                   command=self.save_report).pack(side="right")
        ttk.Button(top, text="Set reference price",
                   command=self.set_reference_price).pack(side="right", padx=8)

        self.stats_table = make_table(tab, [
            ("product", "Product", 150), ("unit", "Unit", 50), ("count", "Count", 50),
            ("mean", "Mean", 65), ("median", "Median", 65), ("min", "Min", 60),
            ("max", "Max", 60), ("std", "Std dev", 65), ("reference", "Reference", 75),
            ("cheapest", "Cheapest market", 130), ("cheapest_avg", "Avg there", 75),
        ], height=10)

        ttk.Label(tab, text="Spike and Watch prices (newest first)",
                  style="Section.TLabel").pack(anchor="w", pady=(14, 0))
        self.alerts_table = make_table(tab, [
            ("level", "Level", 70), ("date", "Date", 90), ("product", "Product", 160),
            ("market", "Market", 130), ("price", "Price (Tk)", 80), ("z", "z", 60),
            ("pct", "% vs ref", 80), ("source", "Source", 70),
        ], height=4)

    def refresh_stats(self) -> None:
        clear_table(self.stats_table)
        for index, row in enumerate(self.manager.statistics()):
            product = row["product"]
            market, average = row["cheapest"]
            if row["count"] == 0:
                numbers = ["0", "-", "-", "-", "-", "-"]
            else:
                numbers = [row["count"], money(row["mean"]), money(row["median"]),
                           money(row["min"]), money(row["max"]), money(row["std"])]
            add_row(self.stats_table, index, row_id=product.product_id, values=(
                product.name, product.unit, *numbers, money(product.reference_price),
                market or "no recent data", money(average),
            ))

        clear_table(self.alerts_table)
        alerts = self.manager.all_alerts()
        records = sorted(self.manager.all_records(), key=lambda r: r.date, reverse=True)
        unusual = [r for r in records if alerts[r.record_id][0] != "Normal"]
        for index, record in enumerate(unusual):
            level, z, pct = alerts[record.record_id]
            add_row(self.alerts_table, index, row_id=record.record_id, level=level, values=(
                level, record.date, self.manager.product_name(record.product_id),
                record.market, f"{record.price:.2f}",
                f"{z:.2f}" if z is not None else "-",
                f"{pct:+.1f}%" if pct is not None else "-",
                record.source,
            ))

    def set_reference_price(self) -> None:
        product_id = selected_id(self.stats_table)
        if product_id is None:
            messagebox.showinfo("Reference price", "Please select a product first.")
            return
        product = self.manager.products[product_id]
        current = f"{product.reference_price:.2f}" if product.reference_price else ""
        text = simpledialog.askstring(
            "Reference price",
            f"Official (TCB) price of {product.name} per {product.unit}.\n"
            "Leave it empty to remove the reference price.",
            initialvalue=current, parent=self)
        if text is None:
            return
        try:
            self.manager.set_reference_price(product_id, text)
        except BazarError as error:
            messagebox.showerror("Could not save", str(error))
            return
        self.refresh_all()
        self.show_product_info()

    def save_report(self) -> None:
        try:
            path = self.manager.save_report()
        except BazarError as error:
            messagebox.showerror("Could not save", str(error))
            return
        messagebox.showinfo("Report saved", f"The report was saved to:\n{path}")

    def build_basket_tab(self) -> None:
        tab = self.basket_tab
        tab.columnconfigure(0, weight=3)
        tab.columnconfigure(1, weight=2)
        tab.rowconfigure(1, weight=1)

        form = ttk.Frame(tab)
        form.grid(row=0, column=0, columnspan=2, sticky="ew")
        ttk.Label(form, text="Product").pack(side="left")
        self.basket_product = ttk.Combobox(form, values=list(self.product_labels),
                                           state="readonly", width=30)
        if self.product_labels:
            self.basket_product.current(0)
        self.basket_product.pack(side="left", padx=(8, 18))

        ttk.Label(form, text="Quantity").pack(side="left")
        self.basket_quantity = ttk.Entry(form, width=8)
        self.basket_quantity.insert(0, "1")
        self.basket_quantity.pack(side="left", padx=(8, 18))
        ttk.Button(form, text="Add / update item", style="Accent.TButton",
                   command=self.add_basket_item).pack(side="left")
        ttk.Button(form, text="Remove selected", command=self.remove_basket_item).pack(
            side="left", padx=8)

        tables = ttk.Frame(tab)
        tables.grid(row=1, column=0, sticky="nsew", pady=(14, 0))
        ttk.Label(tables, text="Items (each at its cheapest market)",
                  style="Section.TLabel").pack(anchor="w")
        self.basket_table = make_table(tables, [
            ("product", "Product", 160), ("quantity", "Quantity", 70),
            ("market", "Cheapest market", 140), ("price", "Price", 70), ("cost", "Cost", 80),
        ], height=6)
        ttk.Label(tables, text="Whole basket from one market",
                  style="Section.TLabel").pack(anchor="w", pady=(14, 0))
        self.totals_table = make_table(tables, [
            ("market", "Market", 170), ("total", "Total (Tk)", 100),
        ], height=4)

        self.build_budget_panel(tab)

    def build_budget_panel(self, tab) -> None:
        panel = soft_panel(tab)
        panel.grid(row=1, column=1, sticky="nsew", padx=(20, 0), pady=(14, 0))

        wrap = int(360 * theme.screen_factor(self))
        panel_title(panel, "Your plan")
        self.basket_summary = tk.Label(panel, text="", bg=theme.SOFT, fg=theme.TEXT,
                                       font=theme.NORMAL, justify="left", wraplength=wrap)
        self.basket_summary.pack(anchor="w", pady=(6, 0))

        panel_line(panel)
        panel_title(panel, "Weekly budget")
        budget_row = tk.Frame(panel, bg=theme.SOFT)
        budget_row.pack(anchor="w", pady=(8, 12))
        tk.Label(budget_row, text="Tk", bg=theme.SOFT, fg=theme.TEXT,
                 font=theme.NORMAL).pack(side="left")
        self.budget_entry = ttk.Entry(budget_row, width=12)
        self.budget_entry.pack(side="left", padx=8)
        ttk.Button(budget_row, text="Save budget", command=self.save_budget).pack(side="left")

        self.budget_bar = ttk.Progressbar(panel, maximum=100,
                                          style=theme.BAR_STYLES["Within budget"])
        self.budget_bar.pack(fill="x")
        self.budget_label = tk.Label(panel, text="", bg=theme.SOFT, font=theme.BOLD,
                                     justify="left", wraplength=wrap)
        self.budget_label.pack(anchor="w", pady=(8, 0))

    def refresh_basket(self) -> None:
        basket = self.manager.basket
        self.budget_entry.delete(0, "end")
        self.budget_entry.insert(0, f"{basket['budget']:g}")

        plan = self.manager.basket_plan()

        clear_table(self.basket_table)
        for index, (product_id, quantity) in enumerate(basket["items"].items()):
            name = self.manager.product_name(product_id)
            if product_id in plan["split_plan"]:
                market, price, cost = plan["split_plan"][product_id]
                values = (name, f"{quantity:g}", market, money(price), money(cost))
            else:
                values = (name, f"{quantity:g}", "no recent price", "-", "-")
            add_row(self.basket_table, index, values, row_id=product_id)

        clear_table(self.totals_table)
        totals = sorted(plan["totals"].items(), key=lambda item: item[1])
        for index, (market, total) in enumerate(totals):
            add_row(self.totals_table, index, (market, money(total)))

        lines = [f"Split plan: Tk {plan['split_total']:.2f}",
                 "(each item at its cheapest market)", ""]
        if plan["best_market"]:
            lines.append(f"Best single market: {plan['best_market']}")
            lines.append(f"Whole basket there: Tk {plan['best_total']:.2f}")
            lines.append("")
            lines.append(f"You save by splitting: Tk {plan['saving']:.2f}")
        else:
            lines.append("No single market has a recent price for every item.")
        if plan["unpriced"]:
            names = ", ".join(self.manager.product_name(pid) for pid in plan["unpriced"])
            lines.append(f"No recent price for: {names} (left out of the totals)")
        self.basket_summary.config(text="\n".join(lines))

        status, message = plan["status"]
        self.budget_bar.config(value=min(plan["budget_percent"], 100),
                               style=theme.BAR_STYLES[status])
        self.budget_label.config(text=f"{status}\n{message}", fg=theme.STATUS_COLOURS[status])

    def add_basket_item(self) -> None:
        product_id = self.product_labels.get(self.basket_product.get())
        try:
            self.manager.set_basket_item(product_id, self.basket_quantity.get())
        except BazarError as error:
            messagebox.showerror("Could not add", str(error))
            return
        self.refresh_all()

    def remove_basket_item(self) -> None:
        product_id = selected_id(self.basket_table)
        if product_id is None:
            messagebox.showinfo("Remove", "Please select an item in the table first.")
            return
        try:
            self.manager.remove_basket_item(product_id)
        except BazarError as error:
            messagebox.showerror("Could not remove", str(error))
            return
        self.refresh_all()

    def save_budget(self) -> None:
        try:
            self.manager.set_budget(self.budget_entry.get())
        except BazarError as error:
            messagebox.showerror("Could not save", str(error))
            return
        self.refresh_all()


class OnlineTab(ttk.Frame):
    """Final-term extension: 40,000+ prices from Chaldal, Shwapno, Prince Bazar and Arogga."""

    def __init__(self, notebook, app: BazarApp):
        super().__init__(notebook, padding=14)
        self.app = app
        self.online = app.online
        self.shown_products = []        # the rows of the products table, in table order
        self.photo_wanted = None        # the photo file of the product clicked last
        self.photo_image = None         # keeps the shown picture alive (Tk needs a reference)
        self.photo_results = queue.Queue()
        self.columnconfigure(0, weight=3)
        self.columnconfigure(1, weight=2)
        self.rowconfigure(1, weight=3)
        self.rowconfigure(3, weight=2)
        self.build_search()
        self.build_staples()
        self.build_check_panel()
        self.refresh_products()
        self.refresh_staples()

    def build_search(self) -> None:
        top = ttk.Frame(self)
        top.grid(row=0, column=0, columnspan=2, sticky="ew")
        ttk.Label(top, text="Search").pack(side="left")
        self.search_entry = ttk.Entry(top, width=24)
        self.search_entry.pack(side="left", padx=(8, 14))
        self.search_entry.bind("<Return>", lambda event: self.refresh_products())

        ttk.Label(top, text="Store").pack(side="left")
        self.store_box = ttk.Combobox(top, values=self.online.stores(), state="readonly",
                                      width=14)
        self.store_box.current(0)
        self.store_box.pack(side="left", padx=(8, 14))

        ttk.Label(top, text="Category").pack(side="left")
        self.category_box = ttk.Combobox(top, values=self.online.categories(),
                                         state="readonly", width=24)
        self.category_box.current(0)
        self.category_box.pack(side="left", padx=(8, 14))
        for box in (self.store_box, self.category_box):
            box.bind("<<ComboboxSelected>>", lambda event: self.refresh_products())

        ttk.Button(top, text="Search", style="Accent.TButton",
                   command=self.refresh_products).pack(side="left")
        ttk.Button(top, text="Show all", command=self.show_all).pack(side="left", padx=8)

        table_row = ttk.Frame(self)
        table_row.grid(row=1, column=0, columnspan=2, sticky="nsew")
        table_frame = ttk.Frame(table_row)
        table_frame.pack(side="left", fill="both", expand=True)
        self.products_table = make_table(table_frame, [
            ("store", "Store", 85), ("name", "Product", 330), ("pack", "Pack", 70),
            ("price", "Price (Tk)", 70), ("unit_price", "Tk per unit", 90),
            ("fair", "Fair price", 75), ("level", "Level", 60),
        ], height=7)
        self.products_table.bind("<<TreeviewSelect>>", lambda event: self.show_photo())
        self.build_photo_panel(table_row)
        self.products_count = ttk.Label(self, text="", style="Muted.TLabel")
        self.products_count.grid(row=2, column=0, columnspan=2, sticky="w", pady=(4, 8))

    def build_photo_panel(self, parent) -> None:
        """The clicked product's photo, next to the products table."""
        panel = soft_panel(parent)
        panel.configure(padx=12, pady=8)
        panel.pack(side="right", fill="y", padx=(12, 0), pady=(6, 0))
        panel_title(panel, "Product photo")
        factor = theme.screen_factor(self)
        box_width = int(PHOTO_WIDTH * factor)
        self.photo_size = int(PHOTO_HEIGHT * factor)     # the photo fits a square this big
        box = tk.Frame(panel, bg="white", width=box_width, height=self.photo_size,
                       highlightthickness=1, highlightbackground=theme.BORDER)
        box.pack(pady=(6, 4))
        box.pack_propagate(False)       # the box keeps its size, whatever it shows
        self.photo_label = tk.Label(box, bg="white", fg=theme.MUTED, font=theme.SMALL,
                                    wraplength=box_width - 16, text=PHOTO_HINT)
        self.photo_label.pack(fill="both", expand=True)
        self.photo_caption = tk.Label(panel, bg=theme.SOFT, fg=theme.TEXT, font=theme.SMALL,
                                      justify="left", anchor="w", wraplength=box_width,
                                      width=1, text="")
        self.photo_caption.pack(fill="x")

    def build_staples(self) -> None:
        frame = ttk.Frame(self)
        frame.grid(row=3, column=0, sticky="nsew")
        ttk.Label(frame, text="The ten app products: online shops (Nov 2026) vs WFP markets",
                  style="Section.TLabel").pack(anchor="w")
        self.staples_table = make_table(frame, [
            ("product", "Product", 115), ("unit", "Unit", 40), ("market", "Market", 60),
            ("cheapest", "Online low", 75), ("median", "Median", 60),
            ("difference", "vs mkt", 55), ("store", "Cheapest shop", 95),
        ], height=6)

    def build_check_panel(self) -> None:
        panel = soft_panel(self)
        panel.grid(row=3, column=1, sticky="nsew", padx=(16, 0))
        panel_title(panel, "Check an online price")

        form = tk.Frame(panel, bg=theme.SOFT)
        form.pack(anchor="w", pady=(6, 4), fill="x")
        tk.Label(form, text="Product", bg=theme.SOFT, fg=theme.TEXT, font=theme.NORMAL).grid(
            row=0, column=0, sticky="w")
        self.check_name = ttk.Entry(form, width=30)
        self.check_name.grid(row=0, column=1, sticky="w", padx=(8, 0), pady=2)
        tk.Label(form, text="Store", bg=theme.SOFT, fg=theme.TEXT, font=theme.NORMAL).grid(
            row=1, column=0, sticky="w")
        self.check_store = ttk.Combobox(form, values=self.online.stores()[1:],
                                        state="readonly", width=16)
        self.check_store.current(0)
        self.check_store.grid(row=1, column=1, sticky="w", padx=(8, 0), pady=2)
        tk.Label(form, text="Price (Tk)", bg=theme.SOFT, fg=theme.TEXT, font=theme.NORMAL).grid(
            row=2, column=0, sticky="w")
        price_row = tk.Frame(form, bg=theme.SOFT)
        price_row.grid(row=2, column=1, sticky="w", padx=(8, 0), pady=2)
        self.check_price_entry = ttk.Entry(price_row, width=10)
        self.check_price_entry.pack(side="left")
        self.check_price_entry.bind("<Return>", lambda event: self.check_price())
        ttk.Button(price_row, text="Check", style="Accent.TButton",
                   command=self.check_price).pack(side="left", padx=8)

        self.check_badge = tk.Label(panel, text="", bg=theme.SOFT, fg="white",
                                    font=theme.BADGE, padx=14, pady=2)
        self.check_badge.pack(anchor="w", pady=(4, 2))
        wrap = int(330 * theme.screen_factor(self))
        self.check_details = tk.Label(panel, bg=theme.SOFT, fg=theme.TEXT, font=theme.NORMAL,
                                      justify="left", wraplength=wrap, text=(
                                          "Type a product with its size, e.g. 'Teer Sugar "
                                          "1kg'. The model guesses a fair price from 40,000 "
                                          "online prices."))
        self.check_details.pack(anchor="w")

    def show_all(self) -> None:
        self.search_entry.delete(0, "end")
        self.store_box.current(0)
        self.category_box.current(0)
        self.refresh_products()

    def refresh_products(self) -> None:
        clear_table(self.products_table)
        self.shown_products = []
        self.photo_wanted = None
        self.show_photo_message(PHOTO_HINT)
        if not self.online.has_data():
            self.products_count.config(text=" ".join(self.online.problems))
            return
        found = self.online.search(self.search_entry.get(), self.store_box.get(),
                                   self.category_box.get())
        self.shown_products = list(found.head(ONLINE_ROWS_SHOWN).itertuples())
        for index, row in enumerate(self.shown_products):
            level = row.level if row.level in config.ALERT_LEVELS else "Normal"
            pack = "-" if pd_missing(row.size_value) else f"{row.size_value:g} {row.size_unit}"
            unit_price = ("-" if pd_missing(row.unit_price)
                          else f"{row.unit_price:,.2f} / {row.base_unit}")
            add_row(self.products_table, index, row_id=str(index), level=level, values=(
                row.store, row.name, pack, f"{row.price:,.2f}", unit_price,
                "-" if pd_missing(row.fair_price) else f"{row.fair_price:,.0f}",
                row.level or "outlier",
            ))
        shown = min(len(found), ONLINE_ROWS_SHOWN)
        self.products_count.config(
            text=f"Showing {shown:,} of {len(found):,} products, by unit (kg, L, pieces), "
                 f"cheapest per unit first. Fair price = the model's guess; "
                 f"Watch / Spike = far above it.")

    def selected_product(self):
        row_id = selected_id(self.products_table)
        return None if row_id is None else self.shown_products[int(row_id)]

    def show_photo(self) -> None:
        """Show the clicked product's photo: from disk, or downloaded once in the background."""
        product = self.selected_product()
        if product is None:
            return
        name = textwrap.shorten(product.name, width=56, placeholder="...")
        self.photo_caption.config(text=f"{name}\n{product.store}, Tk {product.price:,.2f}")
        try:
            path = online_photos.local_file(product.store, product.image_path)
        except online_photos.PhotoError as error:
            self.photo_wanted = None
            self.show_photo_message(str(error))
            return
        self.photo_wanted = path
        if path.exists():
            self.draw_photo(path)
            return
        self.show_photo_message("Downloading the photo...")
        threading.Thread(target=self.download_photo, daemon=True,
                         args=(product.store, product.image_path, path)).start()
        self.after(PHOTO_POLL_MS, self.poll_photo)

    def download_photo(self, store: str, image_path: str, path) -> None:
        """Runs in a helper thread, so the window does not freeze. It must not touch any
        widget (Tk is not thread-safe): it only puts the result in the queue."""
        try:
            online_photos.fetch_photo(store, image_path)
            self.photo_results.put((path, ""))
        except online_photos.PhotoError as error:
            self.photo_results.put((path, str(error)))
        except Exception as error:      # never leave poll_photo waiting forever
            self.photo_results.put((path, f"The photo could not be shown: {error}"))

    def poll_photo(self) -> None:
        """Check (on the window's own thread) whether a download has finished."""
        try:
            path, error = self.photo_results.get_nowait()
        except queue.Empty:
            self.after(PHOTO_POLL_MS, self.poll_photo)
            return
        if path != self.photo_wanted:
            return                      # another product was clicked in the meantime
        if error:
            self.show_photo_message(error)
        else:
            self.draw_photo(path)

    def draw_photo(self, path) -> None:
        try:
            picture = online_photos.load_photo(path, self.photo_size)
        except online_photos.PhotoError as error:
            self.show_photo_message(str(error))
            return
        self.photo_image = ImageTk.PhotoImage(picture, master=self)
        self.photo_label.config(image=self.photo_image, text="")

    def show_photo_message(self, text: str) -> None:
        self.photo_label.config(image="", text=text)
        self.photo_image = None
        if text == PHOTO_HINT:
            self.photo_caption.config(text="")

    def refresh_staples(self) -> None:
        clear_table(self.staples_table)
        staples = self.online.staples
        for index, (product_id, row) in enumerate(staples.iterrows()):
            difference = row["online_vs_market_percent"]
            add_row(self.staples_table, index, values=(
                self.app.manager.product_name(product_id), row["unit"],
                money(row["wfp_price"]), money(row["online_min"]), money(row["online_median"]),
                "-" if pd_missing(difference) else f"{difference:+.0f}%",
                row["cheapest_store"],
            ))

    def check_price(self) -> None:
        self.check_details.config(text="Working... (the first check trains the model, "
                                       "a few seconds)")
        self.update_idletasks()
        try:
            result = self.online.check_price(self.check_name.get(), self.check_store.get(),
                                             self.check_price_entry.get())
        except BazarError as error:
            self.check_badge.config(text="", bg=theme.SOFT)
            self.check_details.config(text=str(error))
            return
        level = result["level"]
        self.check_badge.config(text=level, bg=theme.BADGE_COLOURS[level])
        self.check_details.config(text=(
            f"Fair price Tk {result['fair_price']:,.0f}, yours Tk {result['price']:,.0f} "
            f"({result['percent']:+.0f}%), z = {result['z']:.2f}\n"
            f"{result['category']}, pack {result['size']}. "
            f"Watch from z {config.ONLINE_WATCH_Z:g}, Spike from z {config.ONLINE_SPIKE_Z:g}."))


def pd_missing(value) -> bool:
    return value is None or value != value


class EditDialog(tk.Toplevel):
    def __init__(self, app: BazarApp, record):
        super().__init__(app)
        self.app = app
        self.record = record
        self.title(f"Edit {record.record_id}")
        self.configure(background=theme.CARD)
        self.resizable(False, False)
        self.transient(app)

        frame = ttk.Frame(self, padding=18)
        frame.pack()
        ttk.Label(frame, text=f"Edit {app.manager.product_name(record.product_id)}",
                  style="Section.TLabel").grid(row=0, column=0, columnspan=2, sticky="w",
                                               pady=(0, 10))

        ttk.Label(frame, text="Market").grid(row=1, column=0, sticky="w", pady=5)
        self.market = ttk.Combobox(frame, values=config.MARKETS, state="readonly", width=22)
        self.market.set(record.market)
        self.market.grid(row=1, column=1, padx=(12, 0), pady=5)

        ttk.Label(frame, text="Date").grid(row=2, column=0, sticky="w", pady=5)
        self.date = ttk.Entry(frame, width=25)
        self.date.insert(0, record.date)
        self.date.grid(row=2, column=1, padx=(12, 0), pady=5)

        ttk.Label(frame, text="Price (Tk)").grid(row=3, column=0, sticky="w", pady=5)
        self.price = ttk.Entry(frame, width=25)
        self.price.insert(0, f"{record.price:g}")
        self.price.grid(row=3, column=1, padx=(12, 0), pady=5)

        buttons = ttk.Frame(frame)
        buttons.grid(row=4, column=0, columnspan=2, sticky="e", pady=(14, 0))
        ttk.Button(buttons, text="Cancel", command=self.destroy).pack(side="right")
        ttk.Button(buttons, text="Save", style="Accent.TButton",
                   command=self.save).pack(side="right", padx=8)

        self.grab_set()

    def save(self) -> None:
        try:
            self.app.manager.update_price(self.record.record_id, self.market.get(),
                                          self.date.get(), self.price.get())
        except BazarError as error:
            messagebox.showerror("Could not save", str(error), parent=self)
            return
        self.destroy()
        self.app.refresh_all()
