students_grades = {}

for average in range (1, 4):
    name = input("Digite seu nome e sobrenome: ")
    test_1 = float(input("Informe sua primeira nota: ").replace(",","."))
    test_2 = float(input("Informe sua segunda nota: ").replace(",","."))

    students_grades[name] = (test_1, test_2)

for name, notas in students_grades.items():
    nota_final = (notas[0] + notas[1]) / 2
    status = "Aprovado"
    if nota_final >= 7:
        print("Você foi aprovado")

    else:
        print("Reprovado")