frase_usuario = input("Digite sua frase: ").lower().split()

count = {}

for word in frase_usuario:
    if word in count:
        count[word] +=1

    else:
        count[word] =1

for word, repeated in count.items():
    if repeated > 1:
        print(f"As palavras {word} apareceu {repeated} vezes ")

