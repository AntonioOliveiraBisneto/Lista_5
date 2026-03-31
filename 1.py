# Tratamento de exceções básicas: Escreva um programa que peça ao usuário dois números e faça a divisão do primeiro pelo segundo. Se o usuário inserir um valor inválido ou tentar dividir por zero, o programa deve exibir uma mensagem de erro apropriada

try:
    x=float(input("entre com um valor: "))
    y=float(input("entre com outro valor: "))
    resultado=x/y
    print(resultado)
except ZeroDivisionError:
    print("não foi possivel realizar a operação, divisão por zero detectada")
finally:
    print("Tenha um bom dia!!!")