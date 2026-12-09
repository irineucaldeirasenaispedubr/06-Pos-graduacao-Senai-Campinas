'''

'16 - Exemplo01.py'

'''

# Seus dados

maquinas = ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10"]
consumo = [120, 150, 100, 200, 250, 300, 350, 400, 450, 500]

print("=" * 45)
print("       Consumo energético por máquina (kWh)")
print("=" * 45)

# Encontra o valor máximo para calcular a proporção das barras

max_consumo = max(consumo)
tamanho_maximo_barra = 25  # Número máximo de blocos para a maior barra

for maquina, valor in zip(maquinas, consumo):

    # Calcula o tamanho proporcional da barra

    tamanho_atual = int((valor / max_consumo) * tamanho_maximo_barra)
    barra = "█" * tamanho_atual
    
    # Exibe formatado: Máquina | Barra de blocos | Valor em kWh

    print(f"{maquina:3} | {barra:<{tamanho_maximo_barra}} {valor} kWh")

print("=" * 45)
