import subprocess
 
print(f"Welcome to your custom password bruteforcer")

pass_file = open("dictionary.txt")
raw_passwords = pass_file.readlines()
pass_file.close()

Passwords = []
for password in raw_passwords:
      clean_line = password.strip()
      Passwords.append(clean_line)
print(f"following passwords were loaded {Passwords}")

for password in Passwords:
    running = subprocess.run(
    ["python3", "level5.py"],
    input = password,
    capture_output = True,
    text = True
    )
    print(f"trying" , password)
    if "Welcome" in running.stdout:
        print(f"Found it", password)
        break
     