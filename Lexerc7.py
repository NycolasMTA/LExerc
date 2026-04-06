frase = input("Digite uma frase: ").lower()

vogais = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}

for caractere in frase:
    if caractere in vogais:
        vogais[caractere] += 1

total = sum(vogais.values())

print(f"\nTotal de vogais é: {total}")
print(f"Letra 'a': {vogais['a']} vezes")
print(f"Letra 'e': {vogais['e']} vezes")
print(f"Letra 'i': {vogais['i']} vezes")
print(f"Letra 'o': {vogais['o']} vezes")
print(f"Letra 'u': {vogais['u']} vezes")