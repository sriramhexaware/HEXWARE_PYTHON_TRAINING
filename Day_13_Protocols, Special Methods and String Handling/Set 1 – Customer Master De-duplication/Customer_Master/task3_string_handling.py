
# Original customer details

name = "  Sriram N  "
email = "  Sriram@GMAIL.COM  "
phone = "9876543210"


# 1. Remove unwanted spaces
clean_name = name.strip()
clean_email = email.strip().lower()

print("Clean Name:", clean_name)
print("Clean Email:", clean_email)


# 2. Split full name
names = clean_name.split()

print("First Name:", names[0])
print("Last Name:", names[1])


# 3. Mask phone number
masked_phone = "*" * 6 + phone[-4:]

print("Masked Phone:", masked_phone)


# 4. String immutability
text = "hello"

print("\nOriginal:", text)
print("Original ID:", id(text))

text = text.upper()

print("Modified:", text)
print("New ID:", id(text))


# 5. String interning
a = "python"
b = "python"

print("\nString Interning:")
print("A ID:", id(a))
print("B ID:", id(b))
print("Same Object:", a is b)
