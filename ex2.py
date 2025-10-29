inventario = ["elmo", "chapeu", "espada", "botas"]
busca = "espada"
for item in inventario:
    if item == busca:
        print(f"{busca.capitalize()} foi encontrada!")
        break
else:
    print("Item nao encontrado no inventario.")