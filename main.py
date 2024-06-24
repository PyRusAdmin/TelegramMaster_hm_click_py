from time import sleep
import loguru
import keyboard
import pyautogui

"""

500 энергии восстанавливается за 2 минуты 38 секунд, что равно 158 секкунам
Если энергии 4000, то на восстановление будет 4000/500*158=1264 секунды (21 минута)

В сутках 1440 минут

1440 / 21 = 68,57 раз восстановится энергия полностью.

68,57 * 4000 = 274 280 монет можно собрать за сутки

"""

sleep_time = int(input('Сколько ожидания нужно? '))

for i in range(sleep_time, 0, -1):
    print(f'Начинаю работу через {i} секунды')
    sleep(1)

while True:  # Бесконечный цикл для выполнения кликов
    current_position = pyautogui.position()  # Получаем текущие координаты курсора
    for _ in range(333):
        pyautogui.click(*current_position)  # Кликаем в текущей позиции курсора
        loguru.logger.debug(f'Клик выполнен')

    # Генерируем случайную паузу
    iss = 1264
    sleep(iss)  # Делаем паузу
    loguru.logger.info(f'Пауза {iss} секунд, для остановки программы нажмите на клавишу "esc"')

    if keyboard.is_pressed('esc'):  # Проверяем, была ли нажата клавиша Esc
        print('Работа завершена')
        break
