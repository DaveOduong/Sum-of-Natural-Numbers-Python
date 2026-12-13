# Sum of Natural Numbers (Python)

A simple Python program that calculates the sum of natural numbers from 1 up to a specified integer.

## How It Works

1. Accepts a non-negative integer `n`.
2. Raises a `ValueError` if `n` is negative.
3. Initializes a running total to zero.
4. Uses a `for` loop to add each integer from 1 to `n`.
5. Returns the final sum.

## Mathematical Formula

**S = n × (n + 1) / 2**

Where:
- **S** = Sum of natural numbers.
- **n** = Last number in the sequence.

## Usage

Run the script:

```bash
python sum_natural.py
```

## Example

```text
Sum(1..10): 55
```

## Technical Details

- **Language:** Python 3
- **Function:** `sum_natural(n)`
- **Loop:** Uses `for` and `range()`.
- **Error handling:** Raises `ValueError` for negative inputs.
- **Return type:** Integer.
- **Time complexity:** O(n)
- **Space complexity:** O(1)
