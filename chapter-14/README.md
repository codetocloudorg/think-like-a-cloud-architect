# Chapter 14: Building an agent you can trust

## Listing 14.1: `quote_extension.py`

A tool for an AI agent that quotes the price of keeping a rented machine for longer. The point is where the rules live. The model supplies a contract number and a date, and nothing else. The customer comes from the session, which your own code creates, so no message can talk the agent into showing somebody else's rental.

It runs on its own, with no AI model and no Azure account.

**You need** Python 3.9 or later. There's nothing to install.

```bash
python3 example.py            # one quote, one clash, one refusal
python3 -m unittest -v        # the tests
```

| File | What it is |
|---|---|
| `quote_extension.py` | The listing, exactly as it's printed in the book |
| `example.py` | Shows it working with made-up data |
| `test_quote_extension.py` | Checks ownership, dates, price and every kind of overlapping booking |

**Watch for**

- The rentals and bookings here are Python dictionaries. A real system would read them from a database.
- It only quotes. Making the change is a separate tool, with the customer's yes in between.
- Two people could still book the same machine at the same moment. Check again, inside a database transaction, when you save.
