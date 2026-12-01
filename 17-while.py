moviesList = ["Titanic","The Godfather","Inception","Jurassic Park"]

# 1 - Iterando valores de uma lista de filmes usando while
print("1 - Iterando valores de uma lista de filmes usando while")
index = 0

while index < len(moviesList):
    print(moviesList[index])
    index += 1

# 2 - Quando a condição for atendida o loop será encerrado
print("2 - Quando a condição for atendida o loop será encerrado")
index = 0

while index < len(moviesList):
    if moviesList[index] == "Inception":
        break
    print(moviesList[index])
    index += 1

# 3 - Quando a condição for atendida o loop vai para a próxima iteração.
print("3 - Quando a condição for atendida o loop vai para a próxima iteração")
index = 0
while index < len(moviesList):
    if moviesList[index] == "Inception":
        index += 1
        continue
    print(moviesList[index])
    index += 1
