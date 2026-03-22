print("                        SISTEMA SAP"                        )
print("Regras para inserir o produto no sistema: EXEMPLO - cambio, volante, pneus, bancos ")
new_products = input("Digite os produtos que chegaram ao armazem: ")

new_products = [items.strip() for items in new_products.split(",")]
home_list = len(new_products)

new_inventory = set(new_products)
final_list = len(new_inventory)

products_duplicates = home_list - final_list

ordered_list = sorted(new_inventory)

print("-" * 10 + "SISTEMA LEAN MANUFACTURING " + "-" * 10)
print(f"Entrada de produtos 19/03/2026: {new_products} ")
print(f"Produtos sem duplicidade: {new_inventory} ")
print(f"Produtos com excesso de estoque: {products_duplicates} ")
print(f"Relatorio pronto para envio: {ordered_list} ")
