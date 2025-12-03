

# Определение персонажей игры.
define e = Character('Санг', color="#927dec",  who_color="#b39f7a")
define m = Character('Мама', color="#f784e3")
define s = Character('Кери', color="#c4ee81")
define v = Character('Голос', color="#7f8379")
define i = Character('Из', color="#ac7d5f")

# Вместо использования оператора image можете просто
# складывать все ваши файлы изображений в папку images.
# Например, сцену bg room можно вызвать файлом "bg room.png",
# а eileen happy — "eileen happy.webp", и тогда они появятся в игре.


# показываем заставку игры при запуске

label splashscreen:
    scene black
    with Pause(1)

    show text "The light of hope" with dissolve
    with Pause(2)

    hide text with dissolve
    with Pause(1)

    return


        
# Игра начинается здесь:
label start:
    
    scene diary page

    "задумывались ли вы, как бывает тяжело, когда не можешь рассказать никому о своих проблемах?"
    "я думаю нет"
    "поэтому, я сейчас вам все покажу"


    scene morning with dissolve
    with Pause(0.2)
    

    e "Прочитай это! Мне нужно, чтобы ты хоть раз посмотрела на меня…"

    m "Зачем?"

    hide scene morning with dissolve
    with Pause(0.2)

    scene school with dissolve
    with Pause(0.2)
    e "Привет, слушай, ты можешь мне помочь?"
    hide scene school with dissolve
    with Pause(0.2)

    scene school2
    with Pause(0.5)
    s "прости,  мне щас немного не до этого."
    scene school222
    with Pause(0.5)

    scene school2222
    s "мы к фестивалю готовимся."
    scene school222

    scene room with dissolve
    with Pause(0.2)
    "Мать проходит мимо комнаты"
    
    e "Хочу, чтобы ты меня слышала!"
    "Мать игнорирует его"

    "Санг сидит за столом. Комната в полумраке, тикают часы. Внутри него ощущение пустоты. Голос в голове шепчет."
    v " Она никогда не будет рядом. Зачем тебе её внимание, если ей всё равно?"
    e " Замолчи… Я не хочу это слышать."

    scene morning with dissolve
    with Pause(0.2)

    "Санг кладёт перед матерью дневник. Она читает газету, не смотря на него."
    e "Попробуй прочитать… хоть раз, пожалуйста."
    m " Зачем? Делай, что хочешь."
    e "Мам, мне больно, ты ведь меня игнорируешь… "

    scene room with dissolve
    with Pause(0.1)

    "Санг один в комнате. Голос становится почти реальным, шепчет в каждом углу."
    v "Как ты не заметил этого?"
    v "Она тебе вовсе не нужна."
    menu:
        "Игнорировать":
            e "буду игнорировать его и он отстанет."
    hide scene room with dissolve
    with Pause(1)
    scene black
    with Pause(0.2)

    scene kabinet 1 with dissolve
    with Pause(0.2)
    i "Я не знаю, как дальше жить… Всё кажется пустым."
    e "Ты уже сделал первый шаг, просто придя сюда."
    e "Давай попробуем понять, что именно вызывает это ощущение?"
    v " Он такой же, как она… никому не нужный."
    "Нет. Я не позволю этому контролировать меня."
    $ good = False
    $ bad = False
    $ ave = False
    label Choice:
        menu:
            "Поддержать клиента мягко":
                e "Ты не один, мы разберём это вместе."
                "доверие формируется, клиент открывается."
                $ good = True 
                call good_end_1


            "Прямо показать реальность":
                e "Жизнь тяжела, и иногда никто не придёт на помощь."
                e "Так что в большинстве случаев ТЫ сам в ответе за свои неудачи"
                e "Ты обратился ко мне и я постараюсь тебе помочь"
                $ bad = False
                jump bad
            "Просто выслушать клиента":
                e "Слушаю вас, но я не вмешиваюсь."

                $ ave = False
                jump ave





    
    return
