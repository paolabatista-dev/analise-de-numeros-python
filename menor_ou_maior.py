numeros = []

for i in range(3):
    n = int(input(f"Digite o {i+1}º valor: "))
    numeros.append(n)

print(f"\nMenor valor: {min(numeros)}")
print(f"Maior valor: {max(numeros)}")
print(f"Média: {sum(numeros)/len(numeros):.2f}")