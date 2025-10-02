# Atividade 08

# Peça ao usuário:
# Nome
# Ano de nascimento
# Calcule sua idade aproximada e mostre a mensagem:
# ___, você tem ___ anos.
nome = (input("Qual o seu nome?:"))
ano_nascimento = int(input("Em que ano você nasceu? "))
ano_atual = 2025
idade = ano_atual - ano_nascimento
print(f"{nome}, você tem {idade} anos.")