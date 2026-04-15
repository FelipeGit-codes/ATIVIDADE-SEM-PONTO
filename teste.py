import os

os.system("cls")


def ler_numeros(quantidade):
    """Função responsável por ler os números e armazená-los em um vetor."""
    vetor_numeros = []
    
    # Laço de repetição para ler a quantidade desejada de números
    for i in range(quantidade):
        while True: # Laço de validação para garantir que o usuário digite um número
            try:
                numero = int(input(f"Digite o {i + 1}º número: "))
                vetor_numeros.append(numero) # Adiciona ao vetor
                break
            except ValueError:
                print("Valor inválido! Por favor, digite um número inteiro.")
                
    return vetor_numeros

def calcular_e_imprimir_estatisticas(numeros):
    """Função responsável por processar o vetor e calcular as estatísticas."""
    # Inicializando as variáveis com 0
    quantidade_pares = 0
    quantidade_impares = 0
    quantidade_positivos = 0
    quantidade_negativos = 0
    soma_pares = 0
    soma_impares = 0
    
    # Processando cada número do vetor usando um laço de repetição
    for num in numeros:
        # Verificando par ou ímpar
        if num % 2 == 0:
            quantidade_pares += 1
            soma_pares += num
        else:
            quantidade_impares += 1
            soma_impares += num

        # Verificando positivo ou negativo (Zero é considerado neutro)
        if num > 0:
            quantidade_positivos += 1
        elif num < 0:
            quantidade_negativos += 1

    # Funções nativas do Python para listas (vetores)
    maior_numero = max(numeros)
    menor_numero = min(numeros)
    soma_geral = sum(numeros)

    # Calculando as médias (com proteção contra divisão por zero)
    media_geral = soma_geral / len(numeros) if len(numeros) > 0 else 0
    media_pares = soma_pares / quantidade_pares if quantidade_pares > 0 else 0
    media_impares = soma_impares / quantidade_impares if quantidade_impares > 0 else 0

    # Imprimindo as estatísticas corrigidas e formatadas corretamente
    print("\n" + "-"*30)
    print("ESTATÍSTICAS DOS NÚMEROS")
    print("-"*30)
    print(f"Números digitados: {numeros}")
    print(f"Quantidade de pares: {quantidade_pares} (Média dos pares: {media_pares:.2f})")
    print(f"Quantidade de ímpares: {quantidade_impares} (Média dos ímpares: {media_impares:.2f})")
    print(f"Quantidade de positivos: {quantidade_positivos}")
    print(f"Quantidade de negativos: {quantidade_negativos}")
    print(f"Maior número: {maior_numero}")
    print(f"Menor número: {menor_numero}")
    print(f"Soma geral: {soma_geral}")
    print(f"Média geral: {media_geral:.2f}")

# Fluxo principal do programa
def main():
    # Define quantos números o programa vai pedir (você pode alterar facilmente aqui)
    total_numeros = 5
    
    # 1. Chama a função que usa o laço para preencher o vetor
    meu_vetor = ler_numeros(total_numeros)
    
    # 2. Passa o vetor para a função que calcula e imprime tudo
    calcular_e_imprimir_estatisticas(meu_vetor)

# Executa o código
if __name__ == "__main__":
    main()