def sum_natural(n):
    if n < 0:
        raise ValueError("N must be non-negative.")
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

if __name__ == "__main__":
    print("Sum(1..10):", sum_natural(10))
