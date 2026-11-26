
numeros = []

for i in range(5):
    numero = int(input("Digite um número: "))
    numeros.append(numero)

print("Números digitados:", numeros)
print("Maior número:", max(numeros))
print("Menor número:", min(numeros))
print("Soma:", sum(numeros))
