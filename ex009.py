import math
coordinates = set()

place_one0 = float(input("Insira a coordenada do primeiro destino: ").replace(",","."))
place_one1 = float(input("Insira a coordenada do segundo destino: ").replace(",","."))
place_two0 = float(input("Insira a coordenada do terceiro destino: ").replace(",","."))
place_two1 = float(input("Insira a coordenada do quarto destino: ").replace(",","."))
place_three0 = float(input("Insira a coordenada do quinto destino: ").replace(",","."))
place_three1 = float(input("Insira a coordenada do sexto destino: ").replace(",","."))

if (place_one0, place_one1) in coordinates:
    print("Coordenadas já existentes. ")

else:
    coordinates.add((place_one0, place_one1))
    print("Coordenada adicionada com sucesso. ")

if (place_two0, place_two1) in coordinates:
    print("Coordenadas já existentes. ")

else:
    coordinates.add((place_two0, place_two1))
    print("Coordenada adicionada com sucesso. ")

if (place_three0, place_three1) in coordinates:
    print("Coordenadas já existentes. ")

else:
    coordinates.add((place_three0, place_three1))
    print("Coordenada adicionada com sucesso. ")


dist_1_2 = math.sqrt((place_two0 - place_one0) ** 2 + (place_two1 - place_one1) ** 2)
dist_2_3 = math.sqrt((place_three0 - place_two0) ** 2 + (place_three1 - place_two1) ** 2)
total_dist = dist_1_2 + dist_2_3

print(f"O total percorrido será de {total_dist}. ")
