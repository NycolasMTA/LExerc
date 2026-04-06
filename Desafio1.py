populacaoInicial = int(input("Número inicial de coelhos: "))
taxaReproducao = float(input("Taxa de reprodução por geração (ex: 0.3 para 30%): "))
taxaMortalidade = float(input("Taxa de mortalidade por geração (ex: 0.1 para 10%): "))
geracoes = int(input("Número de gerações a simular: "))

print("\n--- Simulação ---\n")

populacao = populacaoInicial

for geracao in range(1, geracoes + 1):
    nascimentos = populacao * taxaReproducao
    mortes = populacao * taxaMortalidade
    populacao = populacao + nascimentos - mortes

    if populacao < 0:
        populacao = 0

    print(f"Geração {geracao}: {round(populacao, 2)} coelhos")

print("\n--- Fim da simulação ---")
print(f"População inicial: {populacaoInicial}")
print(f"População final após {geracoes} gerações: {round(populacao, 2)}")