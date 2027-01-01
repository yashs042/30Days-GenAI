import random

length=int(input("Enter a desired password length : "))
password=""
chars="asdfg&hj%klq$werty#5i4o321p@"
for i in range(length):
  password = password+random.choice(chars)

print(password)