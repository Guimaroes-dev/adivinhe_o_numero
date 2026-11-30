import random

print('=== SEJA BEM VINDO AO JOGO DE ADIVINHAÇÃO ===')
print('Escolha a dificuldade:')
print('1 - Fácil (1 a 50)')
print('2 - Médio (1 a 100)')
print('3 - Difícil (1 a 500)')

dificuldade = input('Digite o número da dificuldade: ')

if dificuldade == '1':
    limite = 50
elif dificuldade == '2':
    limite = 100
elif dificuldade == '3':
    limite = 500
else:
    print('Dificuldade inválida!')
    exit()

numero_secreto = random.randint(1, limite)

tentativas = 0

while True:
    try:
        palpite = int(input(f'Dê um palpite entre 1 e {limite}: '))
    except:
        print('Você precisa digitar um número!')
        continue

    tentativas += 1

    if palpite < numero_secreto:
        print('O número secreto é MAIOR.')
    elif palpite > numero_secreto:
        print('O número secreto é MENOR.')
    else:
        print('🎉 Parabéns! Você acertou!')
        print('Você precisou de', tentativas, 'tentativas.')
        break