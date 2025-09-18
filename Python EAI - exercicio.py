idade = int(input("Digite sua idade: "))

if idade < 16:
    print("INFELIZMENTE VOCE AINDA NAO PODE TIRAR A CARTEIRA DE MOTORISTA")
elif idade >= 18 and idade <= 35:
    print("VOCE PODE DIRIGIR CAMINHOES")
elif idade >= 36 and idade <= 60:
    print("VOCE SO PODE DIRIGIR LIGEIROS")
elif idade > 60:
    print("INFELIZMENTE SO PODE CONDUZIR COM UM COPILOTO")
else:
    # Caso a idade seja entre 16 e 17
    print("VOCE AINDA NAO PODE DIRIGIR CAMINHOES, MAS PODE SE PREPARAR PARA A CNH")
