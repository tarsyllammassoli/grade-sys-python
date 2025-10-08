lista_notas = []
nota_aluno1 = []
nota_aluno2 = []
nota_aluno3 = []
nota_aluno4 = []


print("-----------------------Sistema de Notas-----------------------")
print("Digite as 3 notas do 1 bimestre de todos os alunos. ")

for nota in range(3):
    notas = float(input(f"Digite a {nota + 1} nota do aluno 1: "))
    nota_aluno1.append(notas)

print("\n")

for nota in range(3):
    notas = float(input(f"Digite a {nota + 1} nota do aluno 2: "))
    nota_aluno2.append(notas)

print("\n")

for nota in range(3):
    notas = float(input(f"Digite a {nota + 1} nota do aluno 3: "))
    nota_aluno3.append(notas)

print("\n")

for nota in range(3):
    notas = float(input(f"Digite a {nota + 1} nota do aluno 4: "))
    nota_aluno4.append(notas)

print("--------------------------Calculo Média de cada aluno---------------------------")

media_aluno1 = 0
media_aluno2 = 0
media_aluno3 = 0
media_aluno4 = 0

media_aluno1 = sum(nota_aluno1) / 3
media_aluno2 = sum(nota_aluno2) / 3
media_aluno3 = sum(nota_aluno3) / 3
media_aluno4 = sum(nota_aluno4) / 3

print(f"Média Aluno 1: {media_aluno1:.2f}")
print(f"Média Aluno 2: {media_aluno2:.2f}")
print(f"Média Aluno 3: {media_aluno3:.2f}")
print(f"Média Aluno 4: {media_aluno4:.2f}")

print("--------------------------------------------------------------------------------")

print("\n")
print("Aluno1:")

if media_aluno1 >= 7.0:
    print("APROVADO")
elif media_aluno1 >= 5.0:
    print("RECUPERAÇÃO")
else:
    print("REPROVADO")

print("\n")
print("Aluno2:")

if media_aluno2 >= 7.0:
    print("APROVADO")
elif media_aluno2 >= 5.0:
    print("RECUPERAÇÃO")
else:
    print("REPROVADO")

print("\n")
print("Aluno3:")

if media_aluno3 >= 7.0:
    print("APROVADO")
elif media_aluno3 >= 5.0:
    print("RECUPERAÇÃO")
else:
    print("REPROVADO")

print("\n")
print("Aluno4:")

if media_aluno4 >= 7.0:
    print("APROVADO")
elif media_aluno4 >= 5.0:
    print("RECUPERAÇÃO")
else:
    print("REPROVADO")

print("--------------------------------------Média da Turma------------------------------------------")
media_turma = 0
media_turma = (media_aluno1 + media_aluno2 + media_aluno3 + media_aluno4) / 4
print(f"Média da turma: {media_turma:.2f}")