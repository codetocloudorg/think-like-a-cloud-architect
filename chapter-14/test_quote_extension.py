"""Tests for Listing 14.1. Run: python3 -m unittest -v"""
import unittest
from datetime import date

from quote_extension import NotAllowed, Session, quote_extension

END = date(2027, 1, 10)
NEW_END = date(2027, 1, 15)
RENTALS = {
    "A": {"customer_id": "c1", "machine_id": "m1", "end": END, "daily_rate": 108}
}


def quote(customer="c1", contract="A", new_end=NEW_END, booked=()):
    return quote_extension(
        Session(customer), contract, new_end, RENTALS, {"m1": list(booked)}
    )


class Ownership(unittest.TestCase):
    def test_another_customer_is_refused(self):
        with self.assertRaises(NotAllowed):
            quote(customer="c2")

    def test_unknown_contract_gets_the_same_answer(self):
        with self.assertRaises(NotAllowed) as not_yours:
            quote(customer="c2")
        with self.assertRaises(NotAllowed) as not_there:
            quote(contract="does-not-exist")
        self.assertEqual(str(not_yours.exception), str(not_there.exception))


class DatesAndPrice(unittest.TestCase):
    def test_price_is_days_times_rate(self):
        self.assertEqual(
            quote(), {"available": True, "extra_days": 5, "price": 540}
        )

    def test_new_date_must_be_later(self):
        for day in (END, date(2027, 1, 9)):
            with self.subTest(day=day), self.assertRaises(ValueError):
                quote(new_end=day)


class Overlaps(unittest.TestCase):
    CASES = [
        ("starts during the extension", (12, 20), False),
        ("began earlier and runs into it", (8, 13), False),
        ("covers all of it", (1, 31), False),
        ("starts the day the rental ends", (10, 11), False),
        ("starts on the new end date", (15, 16), False),
        ("starts after the new end date", (16, 20), True),
        ("finished before", (2, 5), True),
    ]

    def test_other_bookings(self):
        for name, (first, last), free in self.CASES:
            with self.subTest(name):
                booking = (date(2027, 1, first), date(2027, 1, last))
                self.assertEqual(quote(booked=[booking])["available"], free)


if __name__ == "__main__":
    unittest.main()
