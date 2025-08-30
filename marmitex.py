# Criação do Menu/Cardápio
# Todos os prints com parênteses vazios, foram colocados única e exclusivamente por questões estéticas, e de legibilidade
# Usarei essa varíavel para facilitar a criação do menu, só para ficar um pouco mais agradável
Linha = "=" * 63

# Menu
print()
print(Linha)
print("===[Bem-vindo ao marmitex do Luís Felipe Soares de Oliveira]===")
print(Linha)
print("=" * 24, "[ CARDÁPIO ]", "=" * 25)
print(Linha)

# Cardápio com os valores
print("==[  Tamanho  |  Bife Acebolado(BA)  |  Filé de Frango(FF)  ]==")
print("==|     P     |       R$ 16.00       |       R$ 15.00       |==")
print("==|     M     |       R$ 18.00       |       R$ 17.00       |==")
print("==|     G     |       R$ 22.00       |       R$ 21.00       |==")
print(Linha)
print()

# Variável que irei utilizar para fazer a contagem do loop
Reais = 0.0

# Loop para realizar o pedido do usuário
while True:
    # Obtendo do usuário o sabor que ele deseja, e confirmando que está dentro do nosso cardápio
    Mistura = input("==[ Qual sabor você deseja? (BA/FF) :")
    while("BA" != Mistura != "FF"):
        Mistura = input("==[ Sabor incorreto, tente novamente (BA/FF) :")
        continue

    # Fazendo o mesmo, só que com o tamanho do prato
    Tamanho = input("==[ Qual o tamanho que deseja? (P/M/G) :")
    while Tamanho != "P" and Tamanho != "M" and Tamanho != "G":
        Tamanho = input("==[ Tamanho incorreto, tente novamente (P/M/G) :")
        continue
    
    # Caso ele escolha o Bife, o cálculo do valor será feito dentro da condicional
    if(Mistura == "BA"):
        if(Tamanho == "P"):
            Valor = 16.00
            # Exibindo o resultado de quanto o usuário vai pagar pelo preto
            print(f"==[ Você pediu um Bife Acebolado tamanho P :R$ {Valor:.2f}")

        elif(Tamanho == "M"):
            Valor = 18.00
            print(f"==[ Você pediu um Bife Acebolado tamanho M :R$ {Valor:.2f}")

        elif(Tamanho == "G"):
            Valor = 22.00
            print(f"==[ Você pediu um Bife Acebolado tamanho G :R$ {Valor:.2f}")

    # Fazendo o mesmo processo acima, porém com o Filé
    if(Mistura == "FF"):
        if(Tamanho == "P"):
            Valor = 15.00
            print(f"==[ Você pediu um Bife Acebolado tamanho P :R$ {Valor:.2f}") 
        
        elif(Tamanho == "M"):
            Valor = 17.00
            print(f"==[ Você pediu um Bife Acebolado tamanho M :R$ {Valor:.2f}")

        elif(Tamanho == "G"):
            Valor = 21.00
            print(f"==[ Você pediu um Bife Acebolado tamanho G :R$ {Valor:.2f}")
    
    # Somando o valor gasto pelo usuário em cada prato, na variável de contagem Reais
    Reais += Valor

    # Verificando se o cliente deseja pedir um novo prato
    print()
    Pergunta = input("==[ Gostaria de pedir mais alguma coisa? (S/N) :")
    # Certificando que o cliente vai colocar o input correto
    while("S" != Pergunta != "N"):
        Pergunta = input("==[ Resposta incorreta, tente novamente (S/N) :")
        continue

    # Caso ele não queira pedir um novo prato, será printado na tela o valor total a ser pago
    if(Pergunta == "N"):
        print(f"==[ Valor total a ser pago: R$ {Reais:.2f}")
        # Encerrando o loop do programa
        break

# Saudações finais
print()
print("==[ Volte sempre! ]")
print()
