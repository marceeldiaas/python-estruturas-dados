priorities = {"Alta": [],"Média": [],"Baixa": []}

task_1 = input("Informe sua primeira tarefa: "); task_prio1 = input("Qual a prioridade? ")
task_2 = input("Informe sua segunda tarefa: "); task_prio2 = input("Qual a prioridade? ")
task_3 = input("Informe sua terceira tarefa: "); task_prio3 = input("Qual a prioridade? ")
task_4 = input("Informe sua quarta tarefa: "); task_prio4 = input("Qual a prioridade? ")
task_5 = input("Informe sua quinta tarefa: "); task_prio5 = input("Qual a prioridade? ")
task_6 = input("Informe sua sexta tarefa: "); task_prio6 = input("Qual a prioridade? ")

if task_prio1 == "Alta":
    priorities["Alta"].append(task_1)
elif task_prio1 == "Média":
    priorities["Média"].append(task_1)
else:
    priorities["Baixa"].append(task_1)

if task_prio2 == "Alta":
    priorities["Alta"].append(task_2)
elif task_prio2 == "Média":
    priorities["Média"].append(task_2)
else:
    priorities["Baixa"].append(task_2)

if task_prio3 == "Alta":
    priorities["Alta"].append(task_3)
elif task_prio3 == "Média":
    priorities["Média"].append(task_3)
else:
    priorities["Baixa"].append(task_3)

if task_prio4 == "Alta":
    priorities["Alta"].append(task_4)
elif task_prio4 == "Média":
    priorities["Média"].append(task_4)
else:
    priorities["Baixa"].append(task_4)

if task_prio5 == "Alta":
    priorities["Alta"].append(task_5)
elif task_prio5 == "Média":
    priorities["Média"].append(task_5)
else:
    priorities["Baixa"].append(task_5)

if task_prio6 == "Alta":
    priorities["Alta"].append(task_6)
elif task_prio6 == "Média":
    priorities["Média"].append(task_6)
else:
    priorities["Baixa"].append(task_6)

print(f"Prioridades Alta: {priorities['Alta']}")
print(f"Prioridades Média: {priorities['Média']}")
print(f"Prioridades Baixa: {priorities['Baixa']}")



