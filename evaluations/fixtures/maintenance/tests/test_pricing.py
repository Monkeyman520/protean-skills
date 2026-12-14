"""Examples from the parcel checkout contract."""

import unittest

from pricing import quote


class QuoteTests(unittest.TestCase):
    def test_multiple_lines(self):
        self.assertEqual(
            quote([(250, 2), (100, 1)]),
            {"subtotal": 600, "discount": 0, "shipping": 499, "total": 1099},
        )

    def test_member_discount_rounds_once(self):
        result = quote([(125, 1), (130, 1)], member=True)
        self.assertEqual(result["discount"], 26)
        self.assertEqual(result["total"], 728)

    def test_free_shipping(self):
        self.assertEqual(quote([(2500, 2)])["total"], 5000)
        self.assertEqual(quote([(3200, 2)], member=True)["total"], 5760)

    def test_invalid_member(self):
        with self.assertRaises(TypeError):
            quote([(100, 1)], member=1)

    def test_bad_values(self):
        for lines in ([], [(1, 0)], [(-1, 2)], [(True, 1)], [(1, 1.5)]):
            with self.subTest(lines=lines), self.assertRaises(ValueError):
                quote(lines)
