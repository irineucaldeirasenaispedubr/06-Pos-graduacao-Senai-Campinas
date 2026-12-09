# Dados do Método do Cotovelo
k_valores = [1, 2, 3, 4, 5, 6, 7, 8]
inercias  = [17.9, 3.9, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

def desenhar_grafico_ascii(x_vals, y_vals, largura=40, altura=10):
    min_x, max_x = min(x_vals), max(x_vals)
    min_y, max_y = min(y_vals), max(y_vals)
    
    # Garante margem superior se max_y for 0
    if max_y == min_y:
        max_y += 1.0

    # Cria a matriz da grelha preenchida com espaços
    grelha = [[' ' for _ in range(largura + 1)] for _ in range(altura + 1)]
    
    # Mapeia coordenadas dos dados para posições na grelha
    pontos_mapeados = []
    for x, y in zip(x_vals, y_vals):
        px = int(round((x - min_x) / (max_x - min_x) * largura)) if max_x > min_x else 0
        py = int(round((y - min_y) / (max_y - min_y) * altura)) if max_y > min_y else 0
        # Inverte o eixo Y para o topo ser o valor máximo
        py_inv = altura - py
        pontos_mapeados.append((px, py_inv))
        grelha[py_inv][px] = '●'

    # Liga os pontos com traços simples para formar a linha
    for i in range(len(pontos_mapeados) - 1):
        x1, y1 = pontos_mapeados[i]
        x2, y2 = pontos_mapeados[i+1]
        
        # Interpolação simples entre os pontos para desenhar a linha
        passos = max(abs(x2 - x1), abs(y2 - y1))
        if passos > 0:
            for p in range(1, passos):
                ix = int(x1 + (x2 - x1) * p / passos)
                iy = int(y1 + (y2 - y1) * p / passos)
                if grelha[iy][ix] == ' ':
                    grelha[iy][ix] = '.'

    print("\n" + "=" * 55)
    print("      MÉTODO DO COTOVELO (Gráfico de Linha no Terminal)")
    print("=" * 55)
    print(f"Inércia (WCSS)")
    
    # Imprime a grelha linha por linha com o eixo Y à esquerda
    for r in range(altura + 1):
        valor_y_atual = max_y - (r / altura) * (max_y - min_y)
        linha_str = "".join(grelha[r])
        print(f"{valor_y_atual:5.1f} | {linha_str}")
    
    # Eixo X
    print("      +" + "-" * largura)
    
    # Rótulos do eixo X
    labels_x = "".join([f"{x:<5}" for x in x_vals])
    print(f"        {labels_x}")
    print(f"                     Número de clusters (K)")
    print("=" * 55)

# Executa a função de desenho
desenhar_grafico_ascii(k_valores, inercias)
print("Análise: O ponto de inflexão nítido (cotovelo) ocorre em K = 3.")
