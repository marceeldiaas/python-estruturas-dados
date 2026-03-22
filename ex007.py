product = {"Smartphone":[1500.00, 1800.00, 2200.00, 2500.00]}

new_price = float(input("Informe o valor do smartphone: ").replace(",", "."))

product["Smartphone"].pop(0)
product["Smartphone"].append(new_price)

print(f"A maior alta registrada foi {max(product["Smartphone"])}")
print(f"A menor alta registrada foi {min(product["Smartphone"])}")

