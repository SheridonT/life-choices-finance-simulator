class FinanceModel:
    """Calculate savings and debt projections month by month."""

    @staticmethod
    def simulate(income, expenses, starting_savings, starting_debt,
                 debt_payment, annual_interest_percent, months):
        savings = float(starting_savings)
        debt = float(starting_debt)
        monthly_rate = annual_interest_percent / 100 / 12

        history = [{"month": 0, "savings": savings, "debt": debt}]

        for month in range(1, months + 1):
            debt += debt * monthly_rate
            payment = min(debt, debt_payment)
            debt -= payment

            # Money left after expenses and debt payment goes to savings.
            savings += income - expenses - payment

            if debt < 0.01:
                debt = 0.0

            history.append({
                "month": month,
                "savings": savings,
                "debt": debt
            })

        return history

    @staticmethod
    def compare(current, alternative):
        """Calculate how the final month differs between two plans."""
        return {
            "savings_difference":
                alternative[-1]["savings"] - current[-1]["savings"],
            "debt_difference":
                alternative[-1]["debt"] - current[-1]["debt"]
        }