contador_multiplos = 0

print("Digite 10 números inteiros:")

for i in range(1, 11):
    num = int(input(f"Número {i}: "))

    if num % 3 == 0:
        contador_multiplos += 1

print("-" * 20)
print(f"Total de múltiplos de 3: {contador_multiplos}")