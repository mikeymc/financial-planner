import pytest
from src.expenses import Expenses


class TestPlanner:

    def test_hello_world(self):
        assert True == True

    def test_get_monthly_calculates_monthly_expenses(self):
        expenses = Expenses()

        monthly_expenses = expenses.get_monthly()

        assert monthly_expenses == 10_321

    def test_get_annual_calcualtes_annual_expenses(self):
        expenses = Expenses()

        annual_expenses = expenses.get_annual()

        assert annual_expenses == 123_852

    def test_get_annual_with_year_calculates_annual_expenses_with_inflation(self):
        expenses = Expenses()

        annual_expenses_2027 = expenses.get_annual(2027)

        assert annual_expenses_2027 == 127_567.56

    def test_get_annual_with_year_calculates_annual_expenses_compounding(self):
        expenses = Expenses()

        annual_expenses_2028 = expenses.get_annual(2028)

        assert annual_expenses_2028 == 131_394.59

    def test_get_monthly_mortgage(self):
        expenses = Expenses()

        expected_principal = 1004.97
        expected_interest = 1286.08
        expected_taxes = 619.79
        expected_insurance = 150
        expected_total = (
            expected_principal + expected_interest + expected_taxes + expected_insurance
        )
        expected_principal_remaining = 560195.03

        monthly_mortgage = expenses.get_monthly_mortgage("08/2020")

        assert monthly_mortgage["principal"] == expected_principal
        assert monthly_mortgage["interest"] == expected_interest
        assert monthly_mortgage["taxes"] == expected_taxes
        assert monthly_mortgage["insurance"] == expected_insurance
        assert monthly_mortgage["total"] == expected_total
        assert monthly_mortgage["principal_remaining"] == expected_principal_remaining

        expected_principal = 1394.15
        expected_interest = 896.90
        expected_taxes = 619.79
        expected_insurance = 150
        expected_total = (
            expected_principal + expected_interest + expected_taxes + expected_insurance
        )
        expected_principal_remaining = 389978.73

        monthly_mortgage = expenses.get_monthly_mortgage("07/2032")

        assert monthly_mortgage["principal"] == expected_principal
        assert monthly_mortgage["interest"] == expected_interest
        assert monthly_mortgage["taxes"] == expected_taxes
        assert monthly_mortgage["insurance"] == expected_insurance
        assert monthly_mortgage["total"] == expected_total
        assert monthly_mortgage["principal_remaining"] == expected_principal_remaining
