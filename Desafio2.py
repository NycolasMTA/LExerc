import random

def escolher_palavra():
    palavras = ["python", "programacao", "computador", "jogo", "forca", "desenvolvimento"]
    return random.choice(palavras)

def exibir_palavra(palavra, letras_acertadas):
    return " ".join([letra if letra in letras_acertadas else "_" for letra in palavra])

def jogar_forca():
    palavra = escolher_palavra()
    letrasAcertadas = set()
    letrasErradas = set()
    tentativasRestantes = 6

    print("---Bem-vindo ao Jogo da Forca!---")
    print(f"A palavra tem {len(palavra)} letras.\n")

    while tentativasRestantes > 0:
        print(f"Palavra: {exibir_palavra(palavra, letrasAcertadas)}")
        print(f"Letras erradas já tentadas: {', '.join(sorted(letrasErradas)) if letrasErradas else 'Nenhuma'}")
        print(f"Tentativas restantes: {tentativasRestantes}\n")

        tentativa = input("Digite uma letra: ").lower().strip()

        if len(tentativa) != 1 or not tentativa.isalpha():
            print("Entrada inválida! Digite apenas uma letra.\n")
            continue

        if tentativa in letrasAcertadas or tentativa in letrasErradas:
            print(f"Você já tentou a letra '{tentativa}'. Tente outra.\n")
            continue

        if tentativa in palavra:
            letrasAcertadas.add(tentativa)
            print(f"Boa! A letra '{tentativa}' está na palavra.\n")
        else:
            letrasErradas.add(tentativa)
            tentativasRestantes -= 1
            print(f"A letra '{tentativa}' não está na palavra. Você perdeu uma tentativa!\n")

        if all(letra in letrasAcertadas for letra in palavra):
            print(f"PARABÉNS! Você ganhou! A palavra era: {palavra}")
            break
    else:
        print(f"Que pena! Você perdeu. A palavra era: {palavra}")

if __name__ == "__main__":
    jogar_forca()