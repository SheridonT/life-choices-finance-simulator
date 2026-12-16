import tkinter as tk
from tkinter import messagebox, ttk

from chart_view import FinanceChart
from finance_model import FinanceModel


class FinanceSimulator:
    """Main window and controls for the Life Choices finance simulator."""

    BG = "#f3f6fb"
    NAVY = "#172b4d"
    MUTED = "#65748b"
    BLUE = "#2f6fed"
    WHITE = "#ffffff"

    DEFAULTS = {
        "income": 3600,
        "expenses": 2500,
        "savings": 1200,
        "debt": 6000,
        "payment": 250,
        "interest": 8,
        "extra": 150,
        "months": 36,
    }

    LABELS = {
        "income": "Monthly take-home income",
        "expenses": "Monthly expenses",
        "savings": "Starting savings",
        "debt": "Starting debt",
        "payment": "Monthly debt payment",
        "interest": "Debt interest per year",
        "extra": "Monthly expense reduction",
        "months": "Projection length",
    }

    SUFFIXES = {
        "income": "CAD / month",
        "expenses": "CAD / month",
        "savings": "CAD",
        "debt": "CAD",
        "payment": "CAD / month",
        "interest": "%",
        "extra": "CAD / month",
        "months": "months",
    }

    def __init__(self, root):
        self.root = root
        self.root.title("Life Choices | Finance Simulator created by Sheridon Thambithurai")
        self.root.geometry("1080x800")
        self.root.minsize(900, 700)
        self.root.configure(bg=self.BG)

        self.variables = {}
        self.configure_styles()
        self.build_window()

    def configure_styles(self):
        style = ttk.Style()

        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("TFrame", background=self.BG)
        style.configure(
            "TLabel",
            background=self.BG,
            foreground=self.NAVY,
            font=("Segoe UI", 10)
        )
        style.configure(
            "Title.TLabel",
            font=("Segoe UI", 25, "bold"),
            foreground=self.NAVY
        )
        style.configure(
            "Subtitle.TLabel",
            font=("Segoe UI", 10),
            foreground=self.MUTED
        )
        style.configure(
            "Section.TLabel",
            font=("Segoe UI", 12, "bold"),
            foreground=self.NAVY
        )
        style.configure(
            "TEntry",
            padding=(8, 7),
            fieldbackground=self.WHITE
        )
        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=(16, 10),
            background=self.BLUE,
            foreground=self.WHITE
        )
        style.map(
            "Primary.TButton",
            background=[("active", "#2459c7")]
        )
        style.configure(
            "Secondary.TButton",
            font=("Segoe UI", 9),
            padding=(12, 9)
        )

    def build_window(self):
        page = ttk.Frame(self.root, padding=(28, 22))
        page.pack(fill="both", expand=True)

        header = ttk.Frame(page)
        header.pack(fill="x", pady=(0, 20))

        title_area = ttk.Frame(header)
        title_area.pack(side="left", fill="x", expand=True)

        ttk.Label(
            title_area,
            text="Life Choices by Sheridon",
            style="Title.TLabel"
        ).pack(anchor="w")

        ttk.Label(
            title_area,
            text="A personal finance scenario planner",
            style="Subtitle.TLabel"
        ).pack(anchor="w", pady=(2, 0))

        ttk.Label(
            header,
            text="FINANCIAL SIMULATOR",
            foreground=self.BLUE,
            font=("Segoe UI", 9, "bold")
        ).pack(side="right", anchor="center")

        self.build_inputs(page)

        actions = ttk.Frame(page)
        actions.pack(fill="x", pady=(14, 14))

        ttk.Button(
            actions,
            text="Compare scenarios",
            style="Primary.TButton",
            command=self.run_comparison
        ).pack(side="left")

        ttk.Button(
            actions,
            text="Load example",
            style="Secondary.TButton",
            command=self.load_example
        ).pack(side="left", padx=(9, 0))

        ttk.Button(
            actions,
            text="Reset",
            style="Secondary.TButton",
            command=self.reset
        ).pack(side="left", padx=9)

        self.summary_frame = tk.Frame(
            page,
            bg=self.WHITE,
            highlightbackground="#e1e7f0",
            highlightthickness=1,
            padx=16,
            pady=13
        )
        self.summary_frame.pack(fill="x", pady=(0, 14))

        tk.Label(
            self.summary_frame,
            text="YOUR PROJECTION",
            bg=self.WHITE,
            fg=self.BLUE,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")

        self.summary = tk.Label(
            self.summary_frame,
            text="Enter your plan, then compare scenarios to see the projected impact.",
            bg=self.WHITE,
            fg=self.NAVY,
            font=("Segoe UI", 10),
            justify="left",
            wraplength=960
        )
        self.summary.pack(anchor="w", pady=(5, 0))

        chart_card = tk.Frame(
            page,
            bg=self.WHITE,
            highlightbackground="#e1e7f0",
            highlightthickness=1
        )
        chart_card.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(
            chart_card,
            height=315,
            background=self.WHITE,
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True, padx=8, pady=8)

        self.chart = FinanceChart(self.canvas)

        ttk.Label(
            page,
            text="Educational estimate only • Actual outcomes vary with rates, fees, and circumstances.",
            style="Subtitle.TLabel"
        ).pack(anchor="w", pady=(10, 0))

    def build_inputs(self, parent):
        section_head = ttk.Frame(parent)
        section_head.pack(fill="x", pady=(0, 8))

        ttk.Label(
            section_head,
            text="Set your starting plan",
            style="Section.TLabel"
        ).pack(side="left")

        ttk.Label(
            section_head,
            text="Adjust any value to explore a different outcome",
            style="Subtitle.TLabel"
        ).pack(side="right")

        card = tk.Frame(
            parent,
            bg=self.WHITE,
            highlightbackground="#e1e7f0",
            highlightthickness=1
        )
        card.pack(fill="x")

        for column in range(4):
            card.columnconfigure(column, weight=1, uniform="field")

        for index, key in enumerate(self.DEFAULTS):
            row, column = divmod(index, 4)

            cell = tk.Frame(card, bg=self.WHITE, padx=14, pady=12)
            cell.grid(row=row, column=column, sticky="nsew")

            tk.Label(
                cell,
                text=self.LABELS[key],
                bg=self.WHITE,
                fg=self.NAVY,
                font=("Segoe UI", 9, "bold")
            ).pack(anchor="w")

            variable = tk.StringVar(value=str(self.DEFAULTS[key]))
            self.variables[key] = variable

            ttk.Entry(
                cell,
                textvariable=variable,
                width=18
            ).pack(fill="x", pady=(7, 3))

            tk.Label(
                cell,
                text=self.SUFFIXES[key],
                bg=self.WHITE,
                fg=self.MUTED,
                font=("Segoe UI", 8)
            ).pack(anchor="w")

    def read_inputs(self):
        try:
            data = {
                key: float(variable.get().replace(",", "").replace("$", ""))
                for key, variable in self.variables.items()
            }
        except ValueError as error:
            raise ValueError("Please enter a number in every field.") from error

        if any(value < 0 for value in data.values()):
            raise ValueError("Values cannot be negative.")

        if not 1 <= data["months"] <= 120:
            raise ValueError("Projection length must be from 1 to 120 months.")

        data["months"] = int(data["months"])
        return data

    def run_comparison(self):
        try:
            data = self.read_inputs()
        except ValueError as error:
            messagebox.showerror("Check your inputs", str(error))
            return

        current = FinanceModel.simulate(
            data["income"],
            data["expenses"],
            data["savings"],
            data["debt"],
            data["payment"],
            data["interest"],
            data["months"]
        )

        alternative_expenses = max(
            0,
            data["expenses"] - data["extra"]
        )

        alternative = FinanceModel.simulate(
            data["income"],
            alternative_expenses,
            data["savings"],
            data["debt"],
            data["payment"],
            data["interest"],
            data["months"]
        )

        self.chart.draw(current, alternative)

        current_end = current[-1]
        alternative_end = alternative[-1]
        differences = FinanceModel.compare(current, alternative)

        payoff_month = next(
            (point["month"] for point in current if point["debt"] == 0),
            None
        )

        if payoff_month:
            payoff_message = (
                f"Current plan becomes debt-free around month {payoff_month}."
            )
        else:
            payoff_message = (
                "Current plan still has debt at the end of this projection."
            )

        self.summary.config(
            text=(
                f"After {data['months']} months  •  "
                f"Current plan: savings {self.money(current_end['savings'])}, "
                f"debt {self.money(current_end['debt'])}  •  "
                f"Alternative: savings {self.money(alternative_end['savings'])}, "
                f"debt {self.money(alternative_end['debt'])}  •  "
                f"Savings difference: "
                f"{self.money(differences['savings_difference'])}.  "
                f"{payoff_message}"
            )
        )

    @staticmethod
    def money(value):
        return f"${value:,.0f}"

    def load_example(self):
        for key, value in self.DEFAULTS.items():
            self.variables[key].set(str(value))

        self.run_comparison()

    def reset(self):
        for key, value in self.DEFAULTS.items():
            self.variables[key].set(str(value))

        self.canvas.delete("all")
        self.summary.config(
            text="Enter your plan, then compare scenarios to see the projected impact."
        )


def main():
    root = tk.Tk()
    FinanceSimulator(root)
    root.mainloop()


if __name__ == "__main__":
    main()