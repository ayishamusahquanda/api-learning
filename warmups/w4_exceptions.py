class InvalidOrderError(Exception):
    pass

def parse_order(row:dict) -> dict:
    if "amount" not in row:
        raise InvalidOrderError("Amount is missing.")
    try:
     amount = float(row["amount"])
    except (ValueError, TypeError):
        raise InvalidOrderError("Amount is not a number.")
    if amount < 0:
       raise InvalidOrderError("Amount is negative")
    row["amount"] = amount
    return row

rows = [
   {"order_id": 1, "amount": 100},
   {"order_id": 2, "amount": "abc"},
   {"order_id": 3, "amount": -5},
   {"order_id": 4, "amount": "250.50"},
   {"order_id": 5},
   {"order_id": 6, "amount": 0},
   {"order_id": 7, "amount": None},
   {"order_id": 8, "amount": 75.5},
   {"order_id": 9, "amount": ""},
   {"order_id": 10, "amount": 40}
]

good_rows = []
for row in rows:
    try:
      good_rows.append(parse_order(row))
    except InvalidOrderError as error:
      print(row["order_id"], error)

print(good_rows)
      