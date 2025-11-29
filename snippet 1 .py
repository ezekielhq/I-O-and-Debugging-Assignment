# snippet1.py
with open("output.txt", "a") as db:
    a = "Hello" + " 1"  # or simply "Hello"
    b = "How do you do?"
    db.write(a + ", " + b + "\n")

print("Output successfully written to output.txt")
