name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Hello", name)

if age >= 18:
    print("Adult")
else:
    print("Under 18")

for i in range(1, 6):
    print("Count:", i)
