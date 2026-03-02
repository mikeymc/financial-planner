from src.mortgage_calculator import MortgageCalculator


class Expenses:

    def __init__(self):
        self.bills_monthly = {
            "electricity_monthly": 250,
            "gas_monthly": 100,
            "water_monthly": 110,
            "internet_monthly": 80,
            "phones_monthly": 66,
            "auto_insurance_monthly": 275,
            "cibor_tv_monthly": 7,
            "spotify_monthly": 18,
            "youtube_monthly": 8,
            "ring_monthly": 13,
            "tesla_connect_monthly": 10,
            "projection_lab_monthly": 10,
            "nord_vpn_monthly": 12,
            "amazon_monthly": 12,
            "groceries_monthly": 700,
            "discretionary_monthly": 2000,
            "medical_insurance_monthly": 2430,
            "apple_monthly": 10,
            "google_monthly": 10,
        }

        self.debts = {"house": 3055, "tesla": 1014, "student_loan": 131}
        self.mortgage_calculator = MortgageCalculator()

    def get_monthly(self):
        sum = 0
        for bill_amount in self.bills_monthly.values():
            sum += bill_amount

        for debt in self.debts.values():
            sum += debt

        return sum

    def get_annual(self, year=2026):
        annual_expenses = 12 * self.get_monthly()
        P = annual_expenses
        r = 0.03
        n = 1
        t = year - 2026

        compounded_expenses = P * (1 + r / n) ** (n * t)
        return round(compounded_expenses, 2)

    def get_monthly_mortgage(self, date_str):
        from datetime import datetime

        target_date = datetime.strptime(date_str, "%m/%Y")
        payment = self.mortgage_calculator._monthly_payment_amount()
        month_number_prev_balance = (
            self.mortgage_calculator._previous_balance_for_month(target_date)
        )
        target_month_interest_payment = (
            self.mortgage_calculator._interest_payment_for_month(target_date)
        )
        target_month_principal_payment = (
            self.mortgage_calculator._principal_payment_for_month(target_date)
        )
        taxes_monthly = self.mortgage_calculator._taxes_monthly()
        insurance_monthly = self.mortgage_calculator._insurance_monthly()

        return {
            "principal": round(target_month_principal_payment, 2),
            "interest": round(target_month_interest_payment, 2),
            "taxes": round(taxes_monthly, 2),
            "insurance": round(insurance_monthly, 2),
            "total": round(
                sum(
                    [
                        target_month_principal_payment,
                        target_month_interest_payment,
                        taxes_monthly,
                        insurance_monthly,
                    ]
                ),
                2,
            ),
            "principal_remaining": round(
                month_number_prev_balance - target_month_principal_payment, 2
            ),
        }
