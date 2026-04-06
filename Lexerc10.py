numeros = list(map(float, input("Digite os números separados por espaço: ").split()))

orden = sorted(set(numeros), reverse=True)

if len(orden) >= 2:
    print(f"O segundo maior número é: {orden[1]}")
else:
    print("Precisa de pelo menos 2 números diferentes!")