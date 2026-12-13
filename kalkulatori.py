print("martivi kalkulatori")
print("airchiet moqmedeba:")
print("1. mimateba (+)")
print("2. gamokleba (-)")
print("3. gamravleba (*)")
print("4. gayofa (/)")
choice = input("sheiybanet moqmedebis nomeri (1/2/3.4): ")
num1 = float(input("sheiyvanet pirveli ricxvi: "))
num2 = float(input("sheiyvanet meore ricxvi: "))
if choice == '1':
    result = num1 + num2
    print("pasuxi:", num1, "+", num2, "=", result)
elif choice == '2':
    result = num1 - num2
    print("pasuxi:", num1, "-", num2, "=", result)
elif choice == '3':
    result = num1 * num2
    print("pasuxi:", num1, "*", num2, "=", result)
elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        print("pasuxi:", num1, "/", num2, "=", result)
    else:
        print("shecdoma: nulze gayofa ar sheidzleba!")
else:
    print("araswori archevania!")
input("gasasvlelad daawiret enters")



    
