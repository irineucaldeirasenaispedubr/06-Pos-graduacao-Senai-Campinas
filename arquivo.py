# [ENTRADA] Leitura dos dados do usuário
nome = input("Digite seu nome: ")

# [PROC] Validação e transformação do texto
if not nome:
    # [ERRO] Tratamento caso o campo esteja vazio
    print("Nome inválido!")
else:
    nome_formatado = nome.strip().upper()
    # [SAIDA] Exibição do resultado final
    print(f"Olá, {nome_formatado}")
