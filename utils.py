import math
import requests
import os

# --------------------
# Fibonacci
# --------------------
def fibonacci(n: int):
    if n < 0:
        raise ValueError("Negative not allowed")

    if n == 0:
        return []

    if n == 1:
        return [0]

    seq = [0, 1]
    for i in range(2, n):
        seq.append(seq[-1] + seq[-2])

    return seq[:n]


# --------------------
# Prime filter
# --------------------
def get_primes(arr):
    def is_prime(x):
        if x < 2:
            return False
        for i in range(2, int(math.sqrt(x)) + 1):
            if x % i == 0:
                return False
        return True

    return [x for x in arr if is_prime(x)]


# --------------------
# LCM
# --------------------
def lcm(arr):
    def lcm2(a, b):
        return abs(a * b) // math.gcd(a, b)

    result = arr[0]
    for num in arr[1:]:
        result = lcm2(result, num)
    return result


# --------------------
# HCF
# --------------------
def hcf(arr):
    result = arr[0]
    for num in arr[1:]:
        result = math.gcd(result, num)
    return result


# --------------------
# Gemini AI call (FIXED)
# --------------------
def ask_ai(question: str):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise Exception("GEMINI_API_KEY not set in .env")

    # ✅ WORKING MODEL + ENDPOINT
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": f"Answer in ONE word only: {question}"}
                ]
            }
        ]
    }

    response = requests.post(url, json=payload, timeout=15)

    if response.status_code != 200:
        print("Gemini error:", response.text)
        raise Exception("Gemini API failed")

    result = response.json()

    text = result["candidates"][0]["content"]["parts"][0]["text"]

    return text.strip().split()[0]
