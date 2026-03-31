# Exceções personalizadas: Escreva uma função que verifica se uma senha possui no mínimo 8 caracteres e pelo menos um número. Se a senha não atender aos requisitos, levante uma exceção com uma mensagem personalizada. Trate a exceção e mostre a mensagem ao usuário.

def senha_completa(lista):
    if len(lista)<8:
        raise ValueError("senha muito curta")
    elif not any(num.isdigit() for num in lista):
        raise ValueError("Senha sem números")
    print("Senha valida")
try:
    lista=input("Digite sua senha: ")
    senha_completa(lista)
except ValueError as erro:
    print(erro)
