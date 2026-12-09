# [ENTRADA] Coleta do valor bruto pelo terminal
valor_texto = input("Digite um número inteiro: ")

# [PROC] Conversão de tipo e cálculo
try:
    numero = int(valor_texto.strip())
    resultado = numero * 2

    # [SAIDA] Apresentação do resultado calculado
    print(f"O dobro de {numero} é {resultado}.")

# [ERRO] Captura de falha quando a entrada não é um inteiro válido
except ValueError:
    print("Entrada inválida: informe apenas dígitos inteiros.")
