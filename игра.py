
inventory = []
done = set()
player = {"health": 100}

levels = {
    1: {"name": "Подготовка к Путешествию",
        "descr": "Давным-давно, в королевстве Элдор, ты, молодой искатель приключений, услышал о древнем портале, ведущем домой. Чтобы пройти через него, нужно собрать необходимые предметы и доказать свою мудрость, решив загадку.",
        "needed_items": ["веревка", "карта", "меч"], "items_available": ["камень", "веревка", "карта", "факел", "меч", "вода"],
        "riddle": "Кто работал в восемь рук, мастерил из нитей круг?", "ans": "паук"},
    2: {"name": "Замок Злого Волшебника",
        "descr": "Ты успешно прошел портал, но очутился в замке злого волшебника Мортимора! Он преграждает твой путь домой. Чтобы одолеть его, ты должен использовать все свои навыки и предметы из инвентаря.",
        "dialogue_start": "Ха-ха! Ты думаешь, так просто уйти? Я не позволю тебе пройти! Только если ты выдержишь мою силу!",
        "spell_ingredients": ["пыль", "лед", "свет"],
        "spell_success_items": {"пыль": "меч", "лед": "вода", "свет": "факел"}, "damage_to_player": 30},
    3: {"name": "Дорога Домой",
        "descr": "После битвы с Мортимором ты оказываешься на перепутье. Ты чувствуешь, что дом совсем близко, но нужно выбрать правильный путь. Помни, только мудрый выбор приведет тебя к порталу домой.",
        "dialogue_start": "Кажется, ты одолел меня... Но твой путь еще не окончен! Выбери правильный путь, или заблудишься навек!",
        "paths": {"сев": "густой лес", "юг": "яркое солнце", "вост": "руины", "зап": "извилистая тропа"},
         "riddles": {
            "сев": {"riddle": "С человеком очень дружит и ему надёжно служит, по хозяйству помогает, в сани он её впрягает?", "ans": "лошадь"},
            "юг": {"riddle": "В норке живёт, зелень жуёт, от лисы и волка убегает бойко?", "ans": "заяц"},
            "вост": {"riddle": "Яркая, пушистая, на дереве живёт, шишки грызёт?", "ans": "белка"},
            "зап": {"riddle": "Сидит на суку, в красную шапочку одет, по дереву стучит, жучков ищет?", "ans": "дятел"}
        }},
}

def show():
    if inventory:
        print("\nИнвентарь:", ", ".join(inventory))
    else:
        print("\nПусто.")
def ask(prompt, valid=None):
    while True:
        ans = input(prompt).lower()
        if valid is None or ans in valid:
            return ans
        print("Неверно.")

def level1():
    global inventory
    print("\n---", levels[1]["name"], "---")
    print(levels[1]["descr"])

    print("\nДоступные действия: осмотр, инв, взять.")

    print("Доступные предметы: камень, веревка, карта, факел, меч, вода")

    print("\nЧто ты хочешь взять? Введи названия предметов через пробел (например: веревка меч карта): ")
    chosen_items = ask("> ").split()

    for item in chosen_items:
        if item in levels[1]["items_available"]:
            if item not in inventory:
                inventory.append(item)
                print(f"Взято: {item}")
            else:
                print(f"У тебя уже есть: {item}")
        else:
            print(f"Нет такого предмета: {item}")

    needed_items_set = set(levels[1]["needed_items"])
    if needed_items_set.issubset(set(inventory)):
        print("\nВсе необходимые предметы собраны! Теперь реши загадку!")
        riddle_ans = ask(f"{levels[1]['riddle']} > ")

        if riddle_ans == levels[1]["ans"]:
            print("\nВерно! Ты готов к путешествию!")
            done.add(1)
        else:
            print("\nНеверно! Ты не можешь покинуть это место!")
    else:
        print("\nТы не собрал все необходимые предметы. Поищи еще.")

def level2():
    global inventory, player
    print("\n---", levels[2]["name"], "---")
    print(levels[2]["descr"])

    print(levels[2]["dialogue_start"])

    damage_taken = 0
    protection_items = [item for item in levels[2]["spell_success_items"].values() if item in inventory]

    print("\nТы должен защититься от магии злого волшебника!")
    for needed_ingr, protection_item in levels[2]["spell_success_items"].items():
        if protection_item in inventory:
            print(f"Ты используешь {protection_item} чтобы защититься от {needed_ingr}!")
            inventory.remove(protection_item)
        else:
            print(f"Волшебник атакует {needed_ingr} и тебе нечем защититься!")
            damage_taken += levels[2]["damage_to_player"]

    player["health"] -= damage_taken
    print(f"\nТы получил урон: {damage_taken}. Твое здоровье: {player['health']}")

    if player["health"] <= 0:
        print("\nТы проиграл! Злой волшебник победил.")
        return

    print("\nТы одолел злого волшебника!")
    done.add(2)

def level3():
    global inventory
    print("\n---", levels[3]["name"], "---")
    print(levels[3]["descr"])

    if 2 not in done:
        print("\nТы еще не готов к этому уровню!")
        return

    if "карта" in inventory:
        print("\nТы достаешь карту из инвентаря и сверяешься с ней.")
    else:
        print("\nТы не взял с собой карту! Придется положиться на интуицию...")
    print(levels[3]["dialogue_start"])

    path = ask("\nВыбери путь: (сев, юг, вост, зап) ", levels[3]["paths"].keys())

    print(f"\nТы отправился на {path}...")

    riddle = levels[3]["riddles"][path]["riddle"]
    ans = levels[3]["riddles"][path]["ans"]

    riddle_ans = ask(f"\n{riddle} > ")

    if riddle_ans == ans:
        print("\nВерно! Ты чувствуешь приближение дома...")
        print("\nТы дома!")
        print("\n=== Конец Путешествия ===\n")
        print("Ты стоишь у порога своего дома, сердце переполняется теплом...")
        print("\nВспоминаются волшебный лес, замок злого волшебника, и перепутье...")
        print("\nЭто было незабываемое приключение, полное опасностей и чудес.")
        print("\nСпасибо за прохождение игры!  Надеюсь, тебе понравилось!")
    else:
        print("\nНеверно! Ты заблудился и никогда не вернешься домой...")
        print("\nУвы, странник, ты заплутал в этих землях. Кажется, тебе снова потребуется помощь, чтобы найти дорогу к дому...")
        print("\nНо не отчаивайся! Возможно, в этот раз тебе улыбнется удача. Спасибо за то, что попробовал!")

    done.add(3)


print("\n Волшебный Мир \n")
print("Ты - искатель приключений, потерявшийся в волшебном мире. Твоя цель - найти дорогу домой. Готов ли ты к этому испытанию?")
start = ask("> (да/нет) ", ["да", "нет"])
if start == "нет":
    print("\nВозвращайся, когда будешь готов!")
    exit()

level1()

if 1 in done:
    level2()

if 2 in done:
    level3()
