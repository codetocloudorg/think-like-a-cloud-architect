"""Shows quote_extension with made-up data. Run: python3 example.py"""
from datetime import date

from quote_extension import NotAllowed, Session, quote_extension

rentals = {
    "KR-1001": {
        "customer_id": "customer-1",
        "machine_id": "lift-45",
        "end": date(2027, 1, 10),
        "daily_rate": 108,
    }
}
# Another customer has booked the same lift from 20 to 25 January.
bookings = {"lift-45": [(date(2027, 1, 20), date(2027, 1, 25))]}

owner = Session(customer_id="customer-1")
stranger = Session(customer_id="customer-2")

print("Five more days:")
print("  ", quote_extension(owner, "KR-1001", date(2027, 1, 15), rentals, bookings))

print("Until 21 January, when somebody else has it:")
print("  ", quote_extension(owner, "KR-1001", date(2027, 1, 21), rentals, bookings))

print("A different customer asks about the same contract:")
try:
    quote_extension(stranger, "KR-1001", date(2027, 1, 15), rentals, bookings)
except NotAllowed as error:
    print("   Refused:", error)
