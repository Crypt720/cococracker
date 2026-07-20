import hashlib

print("Welcome to your custom fast password bruteforcer")

# 1. Load the passwords exactly like you did
with open("dictionary.txt") as f:
    passwords = [line.strip() for line in f]

# 2. Load the target hash from the challenge file
correct_pw_hash = open('level5.hash.bin', 'rb').read()

# 3. Use the exact hashing function from level5.py
def hash_pw(pw_str):
    pw_bytes = bytearray()
    pw_bytes.extend(pw_str.encode())
    m = hashlib.md5()
    m.update(pw_bytes)
    return m.digest()

# 4. Check them instantly in memory
print("Cracking...")
for password in passwords:
    if hash_pw(password) == correct_pw_hash:
        print(f"\n[+] Found it! The password is: {password}")
        print("Now you can just run level5.py normally and type this in!")
        break
else:
    print("\n[-] Password not found in the dictionary.")