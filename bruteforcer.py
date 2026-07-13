import subprocess
 
print(f"Welcome to your custom password bruteforcer")

pass_file = open("passwords.txt")
raw_passwords = pass_file.readlines()
pass_file.close()

Passwords = []
for list in raw_passwords:
      clean_line = list.strip()
      Passwords.append(clean_line)
print(f"Passfile loaded {Passwords}")

running = subprocess.run(password_checker.py)


