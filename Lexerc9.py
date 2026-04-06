numeros = []
n = int(input("Quantos números deseja informar? "))

for i in range(n):
    num = int(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

referencia = int(input("Digite o valor de referência: "))

contagem = 0
for num in numeros:
    if num < referencia:
        contagem += 1

print(f"\nDos {n} números informados, {contagem} são menores que {referencia}.")