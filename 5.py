# Simulação de transações: Crie um programa que simule uma transferência bancária. Peça ao usuário o saldo da conta e o valor da transferência. Caso o saldo seja insuficiente, levante uma exceção do tipo ValueError com a mensagem "Saldo insuficiente". Trate a exceção adequadamente e informe o usuário.

def transferencia_bancaria(saldo, valor):
    if saldo<valor:
        raise ("sem dinheiro")
    saldo-=valor
    return saldo
try:
    saldo=float(input("Qual seu saldo Atual"))
    valor=float(input("Valor da Transferencia"))
    saldo_2=transferencia_bancaria(saldo, valor)
    print("tranferencia feita com sucesso :)")
    print(f"saldo: {saldo_2:.f2}")
except ValueError as erro:
    print(f"erro{erro}")
except Exception:
    print("Só numeros")