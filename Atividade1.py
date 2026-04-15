import os

def logoSenai():
    os.system("cls || clear")
    print("=== SENAI === ")

def classificar_imc(imc):
    if imc <= 18.5:
        return "Abaixo do peso "
    elif imc <= 25:
        return "Peso normal"
    elif imc <= 30:
        return "Sobrepeso"
    elif imc <= 35:
        return "Obesidade I"
    elif imc <= 40:
        return "Obesidade grau II"
    else:
        return "Obesidade grau III(Mórbida)"
        

nomes = []
idades = []
alturas = []
pesos = []


while True:
    logoSenai()
    nome = input("Digite o nome do usuário (ou digite 'sair' para encerrar): ")
    
    if nome.lower() == 'sair':
        break
    
    idade = int(input("Digite a idade do usuário: "))
    altura = float(input("Digite a altura do usuário (em metros): "))
    peso = float(input("Digite o peso do usuário (em quilogramas): "))
    
    nomes.append(nome)
    idades.append(idade)
    alturas.append(altura)
    pesos.append(peso)
    imc = peso / (altura ** 2)

logoSenai()
print("\nDados dos usuários:")
for i in range(len(nomes)):
    print(f"Usuário {i+1}:")
    print("Nome:", nomes[i])
    print("Idade:", idades[i])
    print("Altura:", alturas[i], "metros")
    print("Peso:", pesos[i], "quilogramas")
    print(f"IMC:", round(imc, 2))
    print("classificação do IMC:", classificar_imc(imc))