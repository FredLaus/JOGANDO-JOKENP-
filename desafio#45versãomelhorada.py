import random

print('=-=-=- JOKENPÔ -=-=-=')
jogo = int(input('PEDRA (1), PAPEL (2) OU TESOURA (3)? '))
jokenpo = random.randint(1, 3)

comp = 0
joga = 0

print(f'Jogada do computador: {jokenpo}')

if jogo == jokenpo:
    print('Empate!')
elif (jogo == 1 and jokenpo == 3) or (jogo == 2 and jokenpo == 1) or (jogo == 3 and jokenpo == 2):
    print('Você ganhou!')
    joga += 1
elif jogo in (1, 2, 3):
    print('O computador ganhou!')
    comp += 1
else:
    print('Opção inválida! Escolha 1, 2 ou 3.')

print('=-=-=-= Placar Final =-=-=-=')
print('COMPUTADOR', comp)
print('JOGADOR   ', joga)
