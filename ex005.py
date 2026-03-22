error_cod = {404: "Not Found", 405: "Method Not Allowed", 406: "Internal Server Error", 407: "Value Error", 408: "Request Timeout"}

cod_usuario = int(input("Digite o código de erro: "))

retorno_1 = error_cod.get (cod_usuario, "Código de erro desconhecido")

if cod_usuario in error_cod:
    print(f"Esse código é existente: {error_cod.get(cod_usuario)}")

elif cod_usuario != error_cod:
    print("Código de erro desconhecido ")
    mensagem = input("Digite uma mensagem para esse novo código ")
    error_cod[cod_usuario] = mensagem
    print("Código de erro adicionado com sucesso ")
    print(f"Dicionario atualizado: {error_cod} ")
