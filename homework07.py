from abc import ABC, abstractmethod


# =========================================================
# 1. PATTERN COMMAND (КОМАНДА)
# =========================================================

class ICommand(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass


# ---------- Receivers ----------
class Light:
    def __init__(self):
        self.is_on = False

    def turn_on(self):
        if not self.is_on:
            self.is_on = True
            print("Свет включен.")
        else:
            print("Свет уже включен.")

    def turn_off(self):
        if self.is_on:
            self.is_on = False
            print("Свет выключен.")
        else:
            print("Свет уже выключен.")


class Door:
    def __init__(self):
        self.is_open = False

    def open(self):
        if not self.is_open:
            self.is_open = True
            print("Дверь открыта.")
        else:
            print("Дверь уже открыта.")

    def close(self):
        if self.is_open:
            self.is_open = False
            print("Дверь закрыта.")
        else:
            print("Дверь уже закрыта.")


class Thermostat:
    def __init__(self, temperature=22):
        self.temperature = temperature

    def increase(self):
        self.temperature += 1
        print(f"Температура увеличена до {self.temperature}°C.")

    def decrease(self):
        self.temperature -= 1
        print(f"Температура уменьшена до {self.temperature}°C.")


class TV:
    def __init__(self):
        self.is_on = False

    def turn_on(self):
        if not self.is_on:
            self.is_on = True
            print("Телевизор включен.")
        else:
            print("Телевизор уже включен.")

    def turn_off(self):
        if self.is_on:
            self.is_on = False
            print("Телевизор выключен.")
        else:
            print("Телевизор уже выключен.")


# ---------- Concrete Commands ----------
class LightOnCommand(ICommand):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turn_on()

    def undo(self):
        self.light.turn_off()


class LightOffCommand(ICommand):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turn_off()

    def undo(self):
        self.light.turn_on()


class DoorOpenCommand(ICommand):
    def __init__(self, door):
        self.door = door

    def execute(self):
        self.door.open()

    def undo(self):
        self.door.close()


class DoorCloseCommand(ICommand):
    def __init__(self, door):
        self.door = door

    def execute(self):
        self.door.close()

    def undo(self):
        self.door.open()


class TempUpCommand(ICommand):
    def __init__(self, thermostat):
        self.thermostat = thermostat

    def execute(self):
        self.thermostat.increase()

    def undo(self):
        self.thermostat.decrease()


class TempDownCommand(ICommand):
    def __init__(self, thermostat):
        self.thermostat = thermostat

    def execute(self):
        self.thermostat.decrease()

    def undo(self):
        self.thermostat.increase()


class TVOnCommand(ICommand):
    def __init__(self, tv):
        self.tv = tv

    def execute(self):
        self.tv.turn_on()

    def undo(self):
        self.tv.turn_off()


class TVOffCommand(ICommand):
    def __init__(self, tv):
        self.tv = tv

    def execute(self):
        self.tv.turn_off()

    def undo(self):
        self.tv.turn_on()


# ---------- Invoker ----------
class Invoker:
    def __init__(self):
        self.history = []

    def run_command(self, command):
        command.execute()
        self.history.append(command)

    def undo_last(self):
        if not self.history:
            print("Ошибка: нет выполненных команд для отмены.")
            return
        last_command = self.history.pop()
        last_command.undo()

    def undo_many(self, count):
        if not self.history:
            print("Ошибка: история команд пуста.")
            return

        for _ in range(min(count, len(self.history))):
            self.undo_last()


def demo_command():
    print("\n" + "=" * 50)
    print("ДЕМОНСТРАЦИЯ ПАТТЕРНА COMMAND")
    print("=" * 50)

    light = Light()
    door = Door()
    thermostat = Thermostat()
    tv = TV()

    invoker = Invoker()

    light_on = LightOnCommand(light)
    light_off = LightOffCommand(light)
    door_open = DoorOpenCommand(door)
    door_close = DoorCloseCommand(door)
    temp_up = TempUpCommand(thermostat)
    temp_down = TempDownCommand(thermostat)
    tv_on = TVOnCommand(tv)

    invoker.run_command(light_on)
    invoker.run_command(door_open)
    invoker.run_command(temp_up)
    invoker.run_command(temp_up)
    invoker.run_command(tv_on)
    invoker.run_command(light_off)
    invoker.run_command(door_close)
    invoker.run_command(temp_down)

    print("\nОтмена 3 последних команд:")
    invoker.undo_many(3)

    print("\nПопытка отмены всех остальных:")
    invoker.undo_many(10)


# =========================================================
# 2. PATTERN TEMPLATE METHOD (ШАБЛОННЫЙ МЕТОД)
# =========================================================

class Beverage(ABC):
    def prepare_recipe(self):
        self.boil_water()
        self.brew()
        self.pour_in_cup()
        if self.customer_wants_condiments():
            self.add_condiments()
        print("Напиток готов.\n")

    def boil_water(self):
        print("Кипятим воду.")

    @abstractmethod
    def brew(self):
        pass

    def pour_in_cup(self):
        print("Наливаем в чашку.")

    @abstractmethod
    def add_condiments(self):
        pass

    def customer_wants_condiments(self):
        return True


class Tea(Beverage):
    def brew(self):
        print("Завариваем чай.")

    def add_condiments(self):
        print("Добавляем лимон.")


class Coffee(Beverage):
    def __init__(self, answer="yes"):
        self.answer = answer

    def brew(self):
        print("Завариваем кофе.")

    def add_condiments(self):
        print("Добавляем сахар и молоко.")

    def customer_wants_condiments(self):
        user_input = self.answer.strip().lower()
        if user_input in ["yes", "y", "да", "д"]:
            return True
        elif user_input in ["no", "n", "нет", "н"]:
            return False
        else:
            print("Некорректный ответ. По умолчанию добавки не добавляются.")
            return False


class HotChocolate(Beverage):
    def brew(self):
        print("Растворяем какао-порошок в горячем молоке.")

    def add_condiments(self):
        print("Добавляем маршмеллоу.")

    def pour_in_cup(self):
        print("Наливаем горячий шоколад в большую кружку.")


def demo_template_method():
    print("\n" + "=" * 50)
    print("ДЕМОНСТРАЦИЯ ПАТТЕРНА TEMPLATE METHOD")
    print("=" * 50)

    print("\nПриготовление чая:")
    tea = Tea()
    tea.prepare_recipe()

    print("Приготовление кофе с добавками:")
    coffee_yes = Coffee("yes")
    coffee_yes.prepare_recipe()

    print("Приготовление кофе без добавок:")
    coffee_no = Coffee("no")
    coffee_no.prepare_recipe()

    print("Приготовление кофе с некорректным ответом:")
    coffee_invalid = Coffee("abc")
    coffee_invalid.prepare_recipe()

    print("Приготовление горячего шоколада:")
    chocolate = HotChocolate()
    chocolate.prepare_recipe()


# =========================================================
# 3. PATTERN MEDIATOR (ПОСРЕДНИК)
# =========================================================

class IMediator(ABC):
    @abstractmethod
    def send_message(self, message, sender):
        pass

    @abstractmethod
    def send_private_message(self, message, sender, receiver_name):
        pass

    @abstractmethod
    def add_user(self, user):
        pass

    @abstractmethod
    def remove_user(self, user):
        pass


class ChatRoom(IMediator):
    def __init__(self):
        self.users = []

    def add_user(self, user):
        self.users.append(user)
        user.chat_room = self
        print(f"[СИСТЕМА] {user.name} присоединился к чату.")
        self.notify_users(f"{user.name} вошел в чат.", user)

    def remove_user(self, user):
        if user in self.users:
            self.users.remove(user)
            print(f"[СИСТЕМА] {user.name} покинул чат.")
            self.notify_users(f"{user.name} покинул чат.", user)
        else:
            print(f"Ошибка: {user.name} не найден в чате.")

    def send_message(self, message, sender):
        if sender not in self.users:
            print(f"Ошибка: {sender.name} не является участником чата.")
            return
        for user in self.users:
            if user != sender:
                user.receive(message, sender.name)

    def send_private_message(self, message, sender, receiver_name):
        if sender not in self.users:
            print(f"Ошибка: {sender.name} не является участником чата.")
            return

        for user in self.users:
            if user.name == receiver_name:
                user.receive(f"(Личное сообщение) {message}", sender.name)
                return

        print(f"Ошибка: пользователь {receiver_name} не найден в чате.")

    def notify_users(self, message, sender):
        for user in self.users:
            if user != sender:
                user.receive(f"[Уведомление] {message}", "Система")


class User:
    def __init__(self, name):
        self.name = name
        self.chat_room = None

    def send(self, message):
        if self.chat_room is None:
            print(f"Ошибка: {self.name} не подключен к чату.")
            return
        print(f"{self.name} отправляет: {message}")
        self.chat_room.send_message(message, self)

    def send_private(self, message, receiver_name):
        if self.chat_room is None:
            print(f"Ошибка: {self.name} не подключен к чату.")
            return
        print(f"{self.name} отправляет личное сообщение для {receiver_name}: {message}")
        self.chat_room.send_private_message(message, self, receiver_name)

    def receive(self, message, sender_name):
        print(f"{self.name} получил сообщение от {sender_name}: {message}")


def demo_mediator():
    print("\n" + "=" * 50)
    print("ДЕМОНСТРАЦИЯ ПАТТЕРНА MEDIATOR")
    print("=" * 50)

    chat = ChatRoom()

    user1 = User("Айдана")
    user2 = User("Али")
    user3 = User("Мадина")
    user4 = User("Ержан")

    chat.add_user(user1)
    chat.add_user(user2)
    chat.add_user(user3)

    print()
    user1.send("Всем привет!")
    user2.send("Привет, Айдана!")
    user3.send_private("Как дела?", "Айдана")

    print()
    chat.remove_user(user2)

    print()
    user1.send("Али вышел из чата.")
    user2.send("Я все еще здесь?")

    print()
    user4.send("Можно написать без входа в чат?")


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":
    demo_command()
    demo_template_method()
    demo_mediator()