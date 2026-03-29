import hashlib
import re

# --- PART 1: The Encryption Logic (Caesar Cipher) ---
def caesar_cipher(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char
    return result

# --- PART 2: Strength Analysis Logic ---
def check_strength(pwd):
    score = 0
    if len(pwd) >= 8: score += 1
    if re.search(r"[0-9]", pwd): score += 1
    if re.search(r"[A-Z]", pwd): score += 1
    if re.search(r"[@$!%*#?&]", pwd): score += 1
    return score

# --- PART 3: Leak Check (With Error Handling) ---
def check_leaks(pwd):
    try:
        import requests
        sha1pw = hashlib.sha1(pwd.encode('utf-8')).hexdigest().upper()
        prefix, suffix = sha1pw[:5], sha1pw[5:]
        res = requests.get(f'https://api.pwnedpasswords.com/range/{prefix}')
        if res.status_code == 200:
            for line in res.text.splitlines():
                h, count = line.split(':')
                if h == suffix: return count
        return 0
    except ImportError:
        return "Install 'requests' to check leaks"

# --- EXECUTION ---
print("--- 🛡️ BCA SECURE TERMINAL ---")
password = input("Create a new password: ")

# 1. Check Strength
strength_score = check_strength(password)
labels = ["Critical", "Low", "Medium", "High", "Strong"]
print(f"Analysis: {labels[strength_score]} Security")

# 2. Encrypt it for "Storage"
secret_key = 7
encrypted_storage = caesar_cipher(password, secret_key)
print(f"Stored version (Encrypted): {encrypted_storage}")

# 3. Check for Leaks
leaks = check_leaks(password)
print(f"Data Breach Status: {leaks} hits found")
