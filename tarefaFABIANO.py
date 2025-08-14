
frase = input("Digite uma frase: ")
vogais = "aeiouAEIOU"
contagem = sum(frase.count(vogal) for vogal in vogais)
print(f"A frase tem {contagem} vogais.")


nomes = ["Ana", "Bruno", "Carlos", "Diana", "Eduardo"]
for nome in nomes:
    print(nome)


frase = input("Digite uma frase: ")
letra = input("Digite uma letra: ")
contagem = frase.count(letra)
print(f"A letra '{letra}' aparece {contagem} vezes.")


numeros = [1, 2, 3, 4, 5]
soma = sum(numeros)
print(f"A soma dos números é {soma}")


multiplos = []
i = 1
while (multiplos) < 10:
    multiplos.append(i * 3)
    i += 1
print(multiplos)


lista = [10, 20, 30, 40, 50]
for item in reversed(lista):
    print(item)


texto = "Olá, mundo!"
novo_texto = texto.replace("a", "@")
print(novo_texto)


soma = 0
while True:
    numero = int(input("Digite um número (0 para parar): "))
    if numero == 0:
        break
    soma += numero
print(f"A soma total é {soma}")