import random
def game():
    player_wins = 0
    comp_wins = 0
    options = ['Камень', 'Ножницы', 'Бумага']
    print('Привет! Сыграем в игру: Камень-Ножницы-Бумага! Правила таковы : Камень бьет ножницы, Ножницы бьют бумагу, Бумага бьет камень.')
    while player_wins < 3 and comp_wins < 3:
        player_choise = input('Выбирай : Камень, Ножницы, Бумага ? ')
        comp_choise = random.choice(options)
        print(f'Компьютер выбрал {comp_choise} ')
        if player_choise == comp_choise:
            print(f'Оба выбрали {player_choise} . Ничья ! ')
            print(f'Счет: {player_wins} - {comp_wins}')
        elif player_choise == 'Ножницы' and comp_choise == 'Бумага' or\
                player_choise == 'Бумага' and comp_choise == 'Камень' or\
                player_choise == 'Камень' and comp_choise == 'Ножницы':
            print(f'Вы выиграли! ')
            player_wins += 1
            print(f'Счет: {player_wins} - {comp_wins}')
        else:
            print(f'Компьютер выиграл! ')
            comp_wins += 1
            print(f'Счет: {player_wins} - {comp_wins}')
    if player_wins == 3:
        print( f'Поздравляю, вы выиграли ! Со счетом {player_wins} - {comp_wins} в свою пользу ! ')
    else:
        print(f'К сожалению, вы проиграли ! Со счетом {player_wins} - {comp_wins} в пользу компьютера ! ')
game()









