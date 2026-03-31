dicionario = {
    "CRINGE" : "ALGO VERGONHOSO",
    "HATER" : "PASSA MAL"
}

palavra = input('digite a palavra que você quer saber o significado')

if palavra in dicionario:
    print("SIGNIFICADO:" , dicionario[palavra])
else:
    print('Palavra não encontrada, tente de novo')
