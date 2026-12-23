import io
import unittest
from decimal import Decimal
from report import summarize

def data(rows):
    return io.StringIO("transaction_id,currency,amount\n" + rows)

class ReportTests(unittest.TestCase):
    def test_totals(self):
        self.assertEqual(summarize(data("1,USD,0.10\n2,USD,0.20\n3,SAR,5\n")), {"USD": Decimal("0.30"), "SAR": Decimal("5")})
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            summarize(data("1,USD,1\n1,USD,1\n"))
    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            summarize(data("1,USD,NaN\n"))
    def test_empty(self):
        self.assertEqual(summarize(data("")), {})
