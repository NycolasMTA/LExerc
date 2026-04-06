import time
import random

sequenciaCaras = 0
lancamentos = 0

while sequenciaCaras < 3:
    resultado = random.choice(["cara", "coroa"])
    lancamentos += 1

    time.sleep(1)

    if resultado == "cara":
        sequenciaCaras += 1
        print(f"Lançamento {lancamentos}: cara")
    else:
        sequenciaCaras = 0
        print(f"Lançamento {lancamentos}: coroa")

print(f"\nTrês caras seguidas após {lancamentos} lançamentos!")