import argparse
import time
import math

# Function to check prime number
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

# Brute Force Method
def brute_force(start, end):
    primes = []
    for num in range(start, end + 1):
        if num > 1:
            count = 0
            for i in range(1, num + 1):
                if num % i == 0:
                    count += 1
            if count == 2:
                primes.append(num)
    return primes

# Basic Method
def basic_method(start, end):
    prime_numbers = []
    for num in range(start, end + 1):
        if is_prime(num):
            prime_numbers.append(num)
    return prime_numbers

# Sieve Method
def sieve_method(start, end):
    sieve = [True] * (end + 1)
    if end >= 0:
        sieve[0] = False
    if end >= 1:
        sieve[1] = False

    for i in range(2, int(math.sqrt(end)) + 1):
        if sieve[i]:
            for j in range(i * i, end + 1, i):
                sieve[j] = False
    prime_numbers = []
    for i in range(start, end + 1):
        if sieve[i]:
            prime_numbers.append(i)
    return prime_numbers

# Main Function
def main():
    parser = argparse.ArgumentParser(
        description="Prime Number Generator"
    )
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    parser.add_argument(
        "--strategy",
        choices=["basic", "sieve", "brute_force"],
        default="basic"
    )
    args = parser.parse_args()
    start = args.start
    end = args.end
    strategy = args.strategy

    # Invalid range check
    if start > end:
        print("Start number should be smaller than end number")
        return

    # Start timer
    start_time = time.time()
    # Choose strategy
    if strategy == "basic":
        result = basic_method(start, end)
    elif strategy == "sieve":
        result = sieve_method(start, end)
    elif strategy == "brute_force":
        result = brute_force(start, end)
    else:
        print("Invalid strategy")
        return
    # End timer
    end_time = time.time()
    total_time = end_time - start_time
    # Output
    print("\nPrime Numbers:", result)
    print("Total Prime Numbers:", len(result))
    print("Strategy Used:", strategy)
    print("Execution Time:", round(total_time, 6), "seconds")

# Run Program
if __name__ == "__main__":
    main()