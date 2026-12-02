def calcular_total(valor, tipo_cliente):
    if valor <= 0:
        raise ValueError("O valor deve ser maior que zero")

    if tipo_cliente not in ("comum", "premium"):
        raise ValueError("Tipo de cliente inválido")

    desconto = 0

    if tipo_cliente == "premium":
        if valor >= 200:
            desconto = 0.10
    else:
        if valor >= 300:
            desconto = 0.05

    total = valor * (1 - desconto)
    return round(total, 2)

# Exemplos de execução 
# print(calcular_total(250, "premium"))
# print(calcular_total(300, "comum"))



print(calcular_total(199.99, "premium"))
print(calcular_total(200, "premium"))
print(calcular_total(200.01, "premium"))

print(calcular_total(299.99, "comum"))
print(calcular_total(300, "comum"))
print(calcular_total(300.01, "comum"))

try:
    print(calcular_total(0, "premium"))
except ValueError as erro:
    print(type(erro).__name__)

print(calcular_total(0.01, "premium"))

try:
    print(calcular_total(100, "vip"))
except ValueError as erro:
    print(type(erro).__name__)

