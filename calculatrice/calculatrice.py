x = input("Tapez un nombre ENTIER. ")
y = input("Tapez un autre nombre ENTIER. ")

if not x.isnumeric() or not y.isnumeric():
    print("Un nombre entier par pitié")
    raise SystemExit("Fin du programme.")

x = int(x)
y = int(y)

operation = input("Entrez l'opération souhaitée ['+', '-', '*', '/'] ")

if operation not in ['+', '-', '*', '/']:
    print("Lisez bien la consigne avant de répondre.")
    raise SystemExit("Fin du programme.")

if operation == "+":
    result = x + y

elif operation == "-":
    result = x - y

elif operation == "*":
    result = x * y

elif operation == "/":
    if y == 0:
        print("On peut pas diviser par 0")
        raise SystemExit
    result = x / y

print(f"Le résultat est: {result}")
