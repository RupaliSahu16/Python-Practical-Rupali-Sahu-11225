text = input("Heyy! Enter a paragraph: ")
password = input("Enter your password: ")

words = text.split()

upper = 0
lower = 0
digits = 0
special = 0
spaces = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

sentences = text.count('.') + text.count('!') + text.count('?')

print("\n===== TEXT REPORT =====")
print("Total words:", len(words))
print("Total sentences:", sentences)
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

print("\nPalindrome words:")
found = False

for word in words:
    w = word.strip(".,!?;:").lower()

    if len(w) > 1 and w == w[::-1]:
        print(w)
        found = True

if not found:
    print("No palindrome words found. Maybe next time!")

print("\nReversed words:")
for word in words:
    print(word[::-1], end=" ")

email = input("\n\nEnter your email: ")
phone = input("Enter your phone number: ")

if "@" in email and email.index("@") > 0:
    pos = email.index("@")
    masked_email = email[0] + "*" * (pos - 1) + email[pos:]
else:
    masked_email = "Invalid email format"

if len(phone) >= 4:
    masked_phone = "*" * (len(phone) - 4) + phone[-4:]
else:
    masked_phone = "Invalid phone number"

print("\n===== MASKED DETAILS =====")
print("Email:", masked_email)
print("Phone:", masked_phone)

score = 0

if len(password) >= 10:
    score += 1

if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    score += 1

if any(ch.isdigit() for ch in password):
    score += 1

if any(not ch.isalnum() and not ch.isspace() for ch in password):
    score += 1

if " " not in password:
    score += 1

print("\n===== PASSWORD REPORT =====")
print("Your password score:", score, "/5")

if score == 5:
    print("Awesome! Your password is super strong! 🔥")
elif score >= 3:
    print("Not bad! Your password is getting stronger.")
else:
    print("Oops! Your password needs some improvement. You got this!")