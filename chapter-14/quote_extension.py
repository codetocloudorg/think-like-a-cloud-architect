from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class Session:
    """Created by our own code after the phone number is verified."""
    customer_id: str

class NotAllowed(Exception):
    pass

def quote_extension(session, contract_id, new_end, rentals, bookings):
    """The model supplies contract_id and new_end. Nothing else."""
    rental = rentals.get(contract_id)

    # Same answer for "not yours" and "doesn't exist", so nobody can
    # use this tool to discover other customers' contract numbers.
    if rental is None or rental["customer_id"] != session.customer_id:
        raise NotAllowed("No such rental on this account.")

    if new_end <= rental["end"]:
        raise ValueError("The new date must be after the current one.")

    # Other customers' bookings. Any overlap is a no, even if the
    # booking began before this rental was due back.
    for start, end in bookings.get(rental["machine_id"], []):
        if start <= new_end and end >= rental["end"]:
            return {"available": False, "promised_from": start}

    days = (new_end - rental["end"]).days
    return {
        "available": True,
        "extra_days": days,
        "price": days * rental["daily_rate"],
    }
