import random
import threading
print('Добро пожаловать в Python - приложение ! ')
print('Здесь ты сможешь  изучать новые темы с помощью карточек и также проверить свои способности . ')
print('Для начала тебе нужно зарегистрироваться . ')

while True:
    login = input('Придумайте логин ( Логин должен быть не короче 5 символов ) : ')
    if len(login) < 5:
        print('Ошибка !!! Логин должен быть не меньше 5 символов !')
    else:
        print('Логин принят !')
        break

while True:
    parol = input('Придумайте пароль ( Пароль должен быть не короче 5 символов и содержать только латинские буквы и цифры ) : ')
    if len(parol) > 5 and parol.isalnum():
        print('Пароль принят !')
        break
    else:
            print('Ошибка !!! ')

print('Теперь нужно войти в свой аккаунт . ')
while True:
    vhodlogin = input('Введите логин : ')
    vhodparol = input('Введите пароль : ')
    if vhodlogin == login and vhodparol == parol:
        print('Успешно ! Вы вошли в аккаунт ')
        break
    else:
        print('Ошибка !!! ')

print('Теперь же сыграем в игру карточки вопрос - ответ')
print('Я буду давать тебе карточки где будут вопросы а также ответы . Ты же должен их учить ! ')
vopros_otvet = ['Сколько планет в солнечной системе ? - В солнечной системе 8 планет .','Какое время года наступает после весны ? - Лето','Как называется самая высокоя гора на планете ? - Эверест','Где работает клоун ? - В цирке','Как называется фигура с пятью углами ? - Пятиугольник']

while True:
    choice = random.choice(vopros_otvet)
    print(choice)
    otvet = input('Если хочешь вытянуть еще одну карточку - Введи *Еще* . Если же хочешь остановиться введи - *STOP*  : ')
    if otvet == 'еще':
        continue
    elif otvet == 'stop':
        break
    else:
        print('Ошибка ! ')

print('Хочешь сыграть в викторину где я буду задавать тебе вопрос а ты же должен отвечать на них .')
viktorinaotvet = input('Введи *Играть* если будешь : ')
while True:
    if viktorinaotvet == 'Играть':
        print('Мы начинаем')
        break
    else:
        print('Введи *Играть* если будешь : ')

vopros = ['Сколько планет в солнечной системе ?','Какое время года наступает после весны ?','Как называется самая высокоя гора на планете ?','Где работает клоун ?V']
otvet = [ '8','Лето','Эверест','В цирке']

pravilno = 0

vybor = random.randint(0,len(vopros)-1)

def timeout():
    print('Время вышло !')
    exit()
t = threading.Timer(30, timeout)
t.start()
otvetpolzovatelya = input(vopros[vybor]+' ')
t.cancel()
if otvetpolzovatelya == otvet[vybor]:
    print('Правильно ! ')
    pravilno += 1
else:
    print('Неправильно, Ответ : ', otvet[vybor])
print(f'Правильных ответов : {pravilno}')


