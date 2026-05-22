from fastapi import FastAPI
import sqlite3
import time
from datetime import datetime
from typing import Literal
import math

# Create FastAPI app
app = FastAPI(
    swagger_ui_parameters={
        "defaultModelsExpandDepth": -1
    }
)

# Database file name
DB_NAME = "prime_logs.db"

# Create database table
def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prime_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            start_number INTEGER,
            end_number INTEGER,
            strategy TEXT,
            total_primes INTEGER,
            execution_time REAL
        )
    """)
    conn.commit()
    conn.close()

# Run table creation
create_table()

# Prime Check Function
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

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

# Prime Number API
@app.get("/primes")
def get_primes(
    start: int,
    end: int,
    strategy: Literal["basic", "sieve", "brute_force"] = "basic"
):

    # Invalid range check
    if start > end:
        return {
            "error": "Start number should be smaller than end number"
        }
    
    # Start timer
    start_time = time.time()

    # Select strategy
    if strategy == "basic":

        result = basic_method(start, end)

    elif strategy == "sieve":

        result = sieve_method(start, end)

    elif strategy == "brute_force":

        result = brute_force(start, end)

    else:

        return {
            "error": "Invalid strategy"
        }

    # End timer
    end_time = time.time()

    total_time = end_time - start_time

    # Database connection
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    # Insert data into database
    cursor.execute("""

        INSERT INTO prime_logs (

            timestamp,
            start_number,
            end_number,
            strategy,
            total_primes,
            execution_time

        )

        VALUES (?, ?, ?, ?, ?, ?)

    """, (

        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        start,
        end,
        strategy,
        len(result),
        total_time
    ))

    conn.commit()
    conn.close()
    # Return response
    return {
        "start": start,
        "end": end,
        "strategy": strategy,
        "prime_numbers": result,
        "total_prime_numbers": len(result),
        "execution_time": round(total_time, 6)
    }