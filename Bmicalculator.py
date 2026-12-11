"""BMI Calculator — a polished Tkinter desktop app.

Originally Abid Hasan's first-semester project (weight in kg, height in
inches). The calculation now lives in :mod:`bmi_core` so it is unit-tested;
this file is only the interface. Run with:  python Bmicalculator.py
"""

from __future__ import annotations

import os
import tkinter as tk
from tkinter import ttk

from bmi_core import calculate_bmi

BG = "#17102B"
CARD = "#241743"
ACCENT = "#8B5CF6"
ACCENT_DARK = "#7C3AED"
TEXT = "#F5F0FF"
MUTED = "#C4B5FD"
ERROR = "#FCA5A5"

CATEGORY_COLORS = {
    "Underweight": "#38BDF8",
    "Normal weight": "#34D399",
    "Overweight": "#FBBF24",
    "Obesity class I": "#FB923C",
    "Obesity class II": "#F87171",
    "Obesity class III": "#EF4444",
}


class BmiApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("BMI Calculator")
        self.geometry("460x620")
        self.minsize(420, 560)
        self.configure(background=BG)
        self._set_icon()

        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TCombobox", fieldbackground=CARD, background=CARD,
                        foreground=TEXT, arrowcolor=TEXT, borderwidth=0)

        card = tk.Frame(self, background=CARD, padx=28, pady=24)
        card.pack(fill="both", expand=True, padx=18, pady=18)

        tk.Label(card, text="BMI Calculator", font=("Segoe UI", 24, "bold"),
                 background=CARD, foreground=TEXT).pack(anchor="w")
        tk.Label(card, text="Know your number. Understand your range.",
                 font=("Segoe UI", 11), background=CARD,
                 foreground=MUTED).pack(anchor="w", pady=(2, 20))

        self.weight_var = tk.StringVar()
        self.height_var = tk.StringVar()
        self.weight_unit = tk.StringVar(value="kg")
        self.height_unit = tk.StringVar(value="in")
        self._field(card, "Weight", self.weight_var, self.weight_unit,
                    ("kg", "lb"))
        self._field(card, "Height", self.height_var, self.height_unit,
                    ("in", "cm", "m"))

        buttons = tk.Frame(card, background=CARD)
        buttons.pack(fill="x", pady=(6, 18))
        tk.Button(buttons, text="Calculate BMI", command=self.calculate,
                  font=("Segoe UI", 12, "bold"), background=ACCENT,
                  foreground="white", activebackground=ACCENT_DARK,
                  activeforeground="white", relief="flat", cursor="hand2",
                  padx=18, pady=10).pack(side="left", expand=True, fill="x")
        tk.Button(buttons, text="Clear", command=self.clear,
                  font=("Segoe UI", 12), background=BG, foreground=TEXT,
                  activebackground=BG, activeforeground=TEXT, relief="flat",
                  cursor="hand2", padx=18, pady=10).pack(
                      side="left", padx=(10, 0))

        self.result_var = tk.StringVar(value="Your BMI will appear here")
        self.category_var = tk.StringVar()
        self.range_var = tk.StringVar()
        self.result_label = tk.Label(
            card, textvariable=self.result_var, font=("Segoe UI", 26, "bold"),
            background=CARD, foreground=TEXT)
        self.result_label.pack()
        self.category_label = tk.Label(
            card, textvariable=self.category_var, font=("Segoe UI", 14, "bold"),
            background=CARD, foreground=MUTED)
        self.category_label.pack(pady=(2, 4))
        tk.Label(card, textvariable=self.range_var, font=("Segoe UI", 11),
                 background=CARD, foreground=MUTED, wraplength=360,
                 justify="center").pack()

        self.gauge = tk.Canvas(card, height=54, background=CARD,
                               highlightthickness=0)
        self.gauge.pack(fill="x", pady=(18, 0))
        self.gauge.bind("<Configure>", lambda _e: self._draw_gauge())
        self._marker_bmi: float | None = None

        tk.Label(card, text="BMI is a screening guide, not medical advice.",
                 font=("Segoe UI", 9, "italic"), background=CARD,
                 foreground=MUTED).pack(side="bottom", pady=(14, 0))
        self.bind("<Return>", lambda _e: self.calculate())

    def _set_icon(self) -> None:
        # The original loaded 'bmi icon.png' unconditionally and crashed
        # when the file was missing; the icon is optional now.
        for name in ("bmi icon.png", "bmi-icon.png", "icon.png"):
            if os.path.exists(name):
                try:
                    self.iconphoto(True, tk.PhotoImage(file=name))
                except tk.TclError:
                    pass
                return

    def _field(self, parent, label, var, unit_var, units) -> None:
        tk.Label(parent, text=label, font=("Segoe UI", 11, "bold"),
                 background=CARD, foreground=TEXT).pack(anchor="w")
        row = tk.Frame(parent, background=CARD)
        row.pack(fill="x", pady=(4, 14))
        entry = tk.Entry(row, textvariable=var, font=("Segoe UI", 14),
                         background=BG, foreground=TEXT,
                         insertbackground=TEXT, relief="flat")
        entry.pack(side="left", expand=True, fill="x", ipady=8, padx=(0, 10))
        ttk.Combobox(row, textvariable=unit_var, values=units, width=6,
                     state="readonly", font=("Segoe UI", 12)).pack(side="left")

    def calculate(self) -> None:
        try:
            weight = float(self.weight_var.get().strip())
            height = float(self.height_var.get().strip())
            result = calculate_bmi(weight, height, self.weight_unit.get(),
                                   self.height_unit.get())
        except ValueError as exc:
            message = str(exc) if str(exc) else "Please enter valid numbers."
            if "could not convert" in message:
                message = "Please enter numbers only."
            self.result_var.set("Check your input")
            self.result_label.configure(foreground=ERROR)
            self.category_var.set(message)
            self.category_label.configure(foreground=ERROR)
            self.range_var.set("")
            self._marker_bmi = None
            self._draw_gauge()
            return
        color = CATEGORY_COLORS[result.category]
        self.result_var.set(f"BMI  {result.bmi:.1f}")
        self.result_label.configure(foreground=color)
        self.category_var.set(result.category)
        self.category_label.configure(foreground=color)
        self.range_var.set(
            f"Healthy weight for your height: "
            f"{result.healthy_min_kg:.1f}–{result.healthy_max_kg:.1f} kg")
        self._marker_bmi = result.bmi
        self._draw_gauge()

    def clear(self) -> None:
        self.weight_var.set("")
        self.height_var.set("")
        self.result_var.set("Your BMI will appear here")
        self.result_label.configure(foreground=TEXT)
        self.category_var.set("")
        self.range_var.set("")
        self._marker_bmi = None
        self._draw_gauge()

    def _draw_gauge(self) -> None:
        canvas = self.gauge
        canvas.delete("all")
        width = max(canvas.winfo_width(), 200)
        bands = [(14, 18.5, "#38BDF8"), (18.5, 25, "#34D399"),
                 (25, 30, "#FBBF24"), (30, 35, "#FB923C"),
                 (35, 40, "#F87171"), (40, 45, "#EF4444")]
        low, high = 14.0, 45.0
        for start, end, color in bands:
            x0 = (start - low) / (high - low) * width
            x1 = (end - low) / (high - low) * width
            canvas.create_rectangle(x0, 18, x1, 34, fill=color, width=0)
        for tick in (18.5, 25, 30, 35, 40):
            x = (tick - low) / (high - low) * width
            canvas.create_text(x, 46, text=f"{tick:g}", fill=MUTED,
                               font=("Segoe UI", 8))
        if self._marker_bmi is not None:
            clamped = min(max(self._marker_bmi, low), high)
            x = (clamped - low) / (high - low) * width
            canvas.create_polygon(x - 7, 2, x + 7, 2, x, 16, fill=TEXT)


if __name__ == "__main__":
    BmiApp().mainloop()
