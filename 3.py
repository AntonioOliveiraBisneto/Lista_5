# Bloco else e finally: Escreva um programa que solicite um número ao usuário. Se o número for maior que 10, exiba uma mensagem dizendo que o número é válido. Utilize o bloco else para imprimir que o programa foi executado com sucesso, e o bloco finally para imprimir "Programa encerrado".

def valida(num):
    return num>0
try:
    num=float(input("Me fala um numero ai: "))
    if valida(num):
        print("Este numero é valido")
    else:
        print("Este numero não é valido")
except:
    print("deu ruim, tente novamente")
finally:
    print("programa encerrado")