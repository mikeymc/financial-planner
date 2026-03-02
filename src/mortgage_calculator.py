class MortgageCalculator:

    def __init__(self):
        from datetime import datetime

        self.MORTGAGE_INTEREST_RATE = 2.75 / 100
        self.HOME_VALUE = 850_000
        self.MORTAGE_TERM_YEARS = 30
        self.INSURANCE_MONTHLY = 150
        self.MORTGAGE_INITIATION_DATE = datetime.strptime("07/2020", "%m/%Y")
        self.PRINCIPAL_LOAN_AMOUNT = 561_200
        self.PROPERTY_TAX_RATE = 0.875
        self.TAXES_MONTHLY = self.HOME_VALUE / 100 * self.PROPERTY_TAX_RATE / 12

    def _monthly_payment_amount(self):
        num_payments_total = self.MORTAGE_TERM_YEARS * 12
        monthly_interest_rate = self.MORTGAGE_INTEREST_RATE / 12

        return (
            self.PRINCIPAL_LOAN_AMOUNT
            * (
                monthly_interest_rate
                * (1 + monthly_interest_rate) ** num_payments_total
            )
            / ((1 + monthly_interest_rate) ** num_payments_total - 1)
        )

    def _previous_balance_for_month(self, date):
        monthly_interest_rate = self.MORTGAGE_INTEREST_RATE / 12
        month_number = self._calculate_months(self.MORTGAGE_INITIATION_DATE, date)
        payment = self._monthly_payment_amount()

        return (
            self.PRINCIPAL_LOAN_AMOUNT
            * (1 + monthly_interest_rate) ** (month_number - 1)
        ) - (payment / monthly_interest_rate) * (
            (1 + monthly_interest_rate) ** (month_number - 1) - 1
        )

    def _interest_payment_for_month(self, date):
        monthly_interest_rate = self.MORTGAGE_INTEREST_RATE / 12
        return self._previous_balance_for_month(date) * monthly_interest_rate

    def _principal_payment_for_month(self, date):
        return self._monthly_payment_amount() - self._interest_payment_for_month(date)

    def _calculate_months(self, begin_date, end_date):
        end_months = end_date.year * 12 + end_date.month
        begin_months = begin_date.year * 12 + begin_date.month

        return end_months - begin_months

    def _taxes_monthly(self):
        return self.TAXES_MONTHLY

    def _insurance_monthly(self):
        return self.INSURANCE_MONTHLY
