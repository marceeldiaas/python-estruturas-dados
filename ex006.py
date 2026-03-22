vacancy_python = {"Ana","Bruno", "Caio"}
vacancy_analyst = {"Caio", "Duda", "Elena"}

print(f"Candidatos inscritos em ambas vagas: {vacancy_python.intersection(vacancy_analyst)}")
print(f"Todos os candidatos inscritos: {vacancy_python.union(vacancy_analyst)}")
print(f"Candidatos de python: {vacancy_python.difference(vacancy_analyst)}")