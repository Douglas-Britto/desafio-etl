# etl.py

usuarios = [
    {"Nome": "Douglas", "Conta": "123", "Cartao": "456"},
    {"Nome": "Maria", "Conta": "789", "Cartao": "012"},
    {"Nome": "João", "Conta": "345", "Cartao": "678"},
    {"Nome": "Ana", "Conta": "901", "Cartao": "234"}
]

# Teste: mostrar os usuários
for usuario in usuarios:
    print(usuario)

# Lista de usuários fictícios
usuarios = [
    {"Nome": "Douglas", "Conta": "123", "Cartao": "456"},
    {"Nome": "Maria", "Conta": "789", "Cartao": "012"},
    {"Nome": "João", "Conta": "345", "Cartao": "678"},
    {"Nome": "Ana", "Conta": "901", "Cartao": "234"}
]

# Transformação: gerar mensagens personalizadas
for usuario in usuarios:
    nome = usuario["Nome"]        # variável com o nome
    conta = usuario["Conta"]      # variável com a conta
    cartao = usuario["Cartao"]    # variável com o cartão
    
    mensagem = f"Olá {nome}, sua conta {conta} está vinculada ao cartão {cartao}."
    print(mensagem)



import csv

usuarios = [
    {"Nome": "Douglas", "Conta": "123", "Cartao": "456"},
    {"Nome": "Maria", "Conta": "789", "Cartao": "012"},
    {"Nome": "João", "Conta": "345", "Cartao": "678"},
    {"Nome": "Ana", "Conta": "901", "Cartao": "234"}
]

mensagens = []
for usuario in usuarios:
    mensagem = f"Olá {usuario['Nome']}, sua conta {usuario['Conta']} está vinculada ao cartão {usuario['Cartao']}."
    print(mensagem)
    mensagens.append({
        "Nome": usuario["Nome"],
        "Conta": usuario["Conta"],
        "Cartao": usuario["Cartao"],
        "Mensagem": mensagem
    })

# Carregamento: salvar em CSV sem pandas
with open("mensagens.csv", "w", encoding="utf-8", newline="") as f:
    campos = ["Nome", "Conta", "Cartao", "Mensagem"]
    writer = csv.DictWriter(f, fieldnames=campos)
    writer.writeheader()
    writer.writerows(mensagens)

print("Mensagens salvas em mensagens.csv (sem pandas)")


import csv

# Abrir e ler o arquivo CSV
with open("mensagens.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    print("\nConteúdo do mensagens.csv:\n")
    for linha in reader:
        print(linha)


import csv

# Extração
usuarios = [
    {"Nome": "Douglas", "Conta": "123", "Cartao": "456"},
    {"Nome": "Maria", "Conta": "789", "Cartao": "012"},
    {"Nome": "João", "Conta": "345", "Cartao": "678"},
    {"Nome": "Ana", "Conta": "901", "Cartao": "234"}
]

# Transformação
mensagens = []
for usuario in usuarios:
    mensagem = f"Olá {usuario['Nome']}, sua conta {usuario['Conta']} está vinculada ao cartão {usuario['Cartao']}."
    print(mensagem)
    mensagens.append({
        "Nome": usuario["Nome"],
        "Conta": usuario["Conta"],
        "Cartao": usuario["Cartao"],
        "Mensagem": mensagem
    })

# Carregamento: salvar em CSV
with open("mensagens.csv", "w", encoding="utf-8", newline="") as f:
    campos = ["Nome", "Conta", "Cartao", "Mensagem"]
    writer = csv.DictWriter(f, fieldnames=campos)
    writer.writeheader()
    writer.writerows(mensagens)

print("\nMensagens salvas em mensagens.csv (sem pandas)")

# Leitura simples do CSV
with open("mensagens.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    print("\nConteúdo do mensagens.csv:\n")
    for linha in reader:
        print(linha)


