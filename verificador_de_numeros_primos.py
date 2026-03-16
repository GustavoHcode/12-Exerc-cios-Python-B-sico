number = 103
primo = True

for i in range(2, number):
    if number % i == 0:
        primo = False
        break

    if primo:
       print(f"{number} é primo")
       break
    else: 
        print(f"{number} não é primo")