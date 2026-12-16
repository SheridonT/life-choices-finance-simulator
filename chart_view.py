class FinanceChart:
    """Draw savings and debt projections on a Tkinter canvas."""

    COLORS = {
        "current_savings": "#2f6fed",
        "current_debt": "#e05a47",
        "alternative_savings": "#16834b",
        "alternative_debt": "#a34db5",
    }

    def __init__(self, canvas):
        self.canvas = canvas

    @staticmethod
    def format_money(value):
        return f"${value:,.0f}"

    def draw(self, current, alternative):
        canvas = self.canvas
        canvas.delete("all")
        canvas.update_idletasks()

        width = max(canvas.winfo_width(), 600)
        height = max(canvas.winfo_height(), 300)
        left, right, top, bottom = 78, width - 28, 42, height - 58

        all_points = current + alternative
        highest = max(
            [point["savings"] for point in all_points]
            + [point["debt"] for point in all_points]
            + [1]
        )

        canvas.create_text(
            left,
            18,
            anchor="w",
            text="Savings & debt projection",
            fill="#172b4d",
            font=("Segoe UI", 12, "bold")
        )

        for tick in range(5):
            y = bottom - (bottom - top) * tick / 4
            value = highest * tick / 4

            canvas.create_line(
                left, y, right, y,
                fill="#edf0f5"
            )

            canvas.create_text(
                left - 9, y,
                anchor="e",
                text=self.format_money(value),
                fill="#65748b",
                font=("Segoe UI", 8)
            )

        canvas.create_line(left, top, left, bottom, fill="#b5bfcd")
        canvas.create_line(left, bottom, right, bottom, fill="#b5bfcd")

        def draw_series(history, key, color):
            points = []
            final_month = max(1, len(history) - 1)

            for item in history:
                x = left + (right - left) * item["month"] / final_month
                y = bottom - (bottom - top) * max(0, item[key]) / highest
                points.extend((x, y))

            if len(points) >= 4:
                canvas.create_line(
                    *points,
                    fill=color,
                    width=3,
                    smooth=True,
                    capstyle="round",
                    joinstyle="round"
                )

        draw_series(current, "savings", self.COLORS["current_savings"])
        draw_series(current, "debt", self.COLORS["current_debt"])
        draw_series(alternative, "savings", self.COLORS["alternative_savings"])
        draw_series(alternative, "debt", self.COLORS["alternative_debt"])

        legend = [
            ("Current savings", self.COLORS["current_savings"]),
            ("Current debt", self.COLORS["current_debt"]),
            ("Alternative savings", self.COLORS["alternative_savings"]),
            ("Alternative debt", self.COLORS["alternative_debt"]),
        ]

        total_legend_width = 4 * 175
        start_x = max(left, (width - total_legend_width) / 2)

        for index, (label, color) in enumerate(legend):
            x = start_x + index * 175

            canvas.create_line(
                x, height - 20, x + 18, height - 20,
                fill=color,
                width=3
            )

            canvas.create_text(
                x + 25, height - 20,
                anchor="w",
                text=label,
                fill="#46546a",
                font=("Segoe UI", 8)
            )

        canvas.create_text(
            left, height - 42,
            anchor="w",
            text="Month 0",
            fill="#65748b",
            font=("Segoe UI", 8)
        )

        canvas.create_text(
            right, height - 42,
            anchor="e",
            text=f"Month {len(current) - 1}",
            fill="#65748b",
            font=("Segoe UI", 8)
        )