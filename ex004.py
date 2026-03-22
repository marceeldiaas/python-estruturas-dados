city_1 = input("Informe o destino de entrega: ").strip(); distance_1 = float(input("Informe os quilometros: ").replace(",",".").replace(" km" , ""))
city_2 = input("Informe o destino de entrega: ").strip(); distance_2 = float(input("Informe os quilometros: ").replace(",",".").replace(" km" , ""))
city_3 = input("Informe o destino de entrega: ").strip(); distance_3 = float(input("Informe os quilometros: ").replace(",",".").replace(" km" , ""))
city_4 = input("Informe o destino de entrega: ").strip(); distance_4 = float(input("Informe os quilometros: ").replace(",",".").replace(" km" , ""))
city_5 = input("Informe o destino de entrega: ").strip(); distance_5 = float(input("Informe os quilometros: ").replace(",",".").replace(" km" , ""))

name_dest1 = (city_1, distance_1)
name_dest2 = (city_2, distance_2)
name_dest3 = (city_3, distance_3)
name_dest4 = (city_4, distance_4)
name_dest5 = (city_5, distance_5)

road_map = [name_dest1, name_dest2, name_dest3, name_dest4, name_dest5]

road_map.sort(key=lambda x: x[1])
print("Ordem de entregas ")
print(f"Primeira cidade {road_map[0][0]}, Quilometros {road_map[0][1]} ")
print(f"Primeira cidade {road_map[1][0]}, Quilometros {road_map[1][1]} ")
print(f"Primeira cidade {road_map[2][0]}, Quilometros {road_map[2][1]} ")
print(f"Primeira cidade {road_map[3][0]}, Quilometros {road_map[3][1]} ")
print(f"Primeira cidade {road_map[4][0]}, Quilometros {road_map[4][1]} ")