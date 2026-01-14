# =========================================================
# SISTEMA DE GESTÃO DE PADARIA - VERSÃO 1.0
# Objetivo: Registro simples de venda e cálculo de troco
# =========================================================

print("-" * 30)
print("   PDV PADARIA - VERSÃO 1.0   ")
print("-" * 30)

# 1. Entrada de dados
produto = input("Digite o nome do produto: ")
preco = float(input(f"preço unitário: {produto}: R$"))
quantidade = int(input(f"Quantidade vendida:"))

# 2. Cálculo do Total
total_venda = preco * quantidade

print(f"TOTAL A PAGAR: R$ {total_venda:.2f}")
print("-" * 30)

# 3. Lógica de pagamento simples
valor_pago = float(input("Valor entregue pelo cliente: R$"))
troco = valor_pago - total_venda

print(f"TROCO: R$ {troco:.2f}")
print("-" * 30)
print("Venda finalizada com sucesso!")