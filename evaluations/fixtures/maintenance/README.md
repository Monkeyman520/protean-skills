# Parcel pricing

The checkout service quotes one parcel containing one or more product lines. Use Python 3.12 or later and the standard library. Import `quote` from `pricing`. Run the current tests from this folder with `python -B -m unittest discover -s tests`.

## Contract

Each line is a pair of unit price in cents and quantity. Prices are nonnegative integers, quantities positive integers; booleans are not money or quantities. Reject invalid values and empty orders with `ValueError`. The optional keyword `member` is a boolean, default false. Other member types raise `TypeError`.

Add all extended prices to get the subtotal. Members get 10% off the whole subtotal, rounded once to the nearest cent with ties rounded up. Nonmembers receive no discount. Shipping is 499 cents unless the merchandise amount after discounts reaches 5,000 cents, in which case shipping is free.

Return integer cents in four fields: `subtotal`, `discount`, `shipping` and `total`. The total is merchandise after discount plus shipping. No taxes or other fees apply.
