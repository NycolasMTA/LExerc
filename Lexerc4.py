inteiro1 = int(input("Digite o primeiro número inteiro: "))
inteiro2 = int(input("Digite o segundo número inteiro: "))

print(f"Números primos entre {inteiro1} e {inteiro2}:")

for num in range(inteiro1, inteiro2 + 1):
    if num > 1:
        eh_primo = True

        for i in range(2, num):
            if num % i == 0:
                eh_primo = False
                break
        if eh_primo:
            print(num, end=" ")