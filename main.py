class Animal:
    def __init__(self, name, age, habitat):
        self.name = name
        self.age = age
        self.habitat = habitat

    def info(self):
        return f"Животное: {self.name}, Возраст: {self.age}, Среда обитания: {self.habitat}"
class Mammal(Animal):
    def __init__(self, name, age, habitat, fur_color, is_domestic):
        super().__init__(name, age, habitat)
        self.fur_color = fur_color
        self.is_domestic = is_domestic

    def info(self):
        base_info = super().info()
        domestic_status = "домашнее" if self.is_domestic else "дикое"
        return f"{base_info}, Цвет шерсти: {self.fur_color}, Тип: {domestic_status}"

    def make_sound(self):
        return f"{self.name} издает звук."

class Reptile(Animal):
    def __init__(self, name, age, habitat, scale_type, is_venomous):
        super().__init__(name, age, habitat)
        self.scale_type = scale_type
        self.is_venomous = is_venomous

    def info(self):
        base_info = super().info()
        venom_status = "ядовитый" if self.is_venomous else "неядовитый"
        return f"{base_info}, Тип чешуи: {self.scale_type}, Статус: {venom_status}"

    def sunbathe(self):
        return f"{self.name} греется на солнце."


class Zoo_show:
    def __init__(self):
        
        self.shows = {
            "Шоу с млекопитающими": (
                "Увлекательное шоу с участием различных млекопитающих.",
                500,
                "Дрессированные животные показывают трюки и взаимодействуют с публикой."
            ),
            "Шоу с пресмыкающимися": (
                "Познавательное шоу с рептилиями, демонстрация поведения и особенностей.",
                300,
                "Экскурсовод рассказывает о видах, а животные показывают свои навыки."
            )
        }

    def show_info(self):
        info_text = "Доступные шоу в зоопарке:\n"
        for show, details in self.shows.items():
            info_text += f"\n{show}:\nОписание: {details[0]}\nЦена: {details[1]} рублей\nКак проходит: {details[2]}\n"
        return info_text

    def choose_ticket(self, show_name):
        if show_name in self.shows:
            description, price, format_desc = self.shows[show_name]
            return f"Вы выбрали '{show_name}'. Цена билета: {price} рублей.\nОписание шоу: {description}\nФормат: {format_desc}"
        else:
            return "Извините, такого шоу нет."

mammal1 = Mammal("Лев", 5, "Саванна", "Золотистый", False)
reptile1 = Reptile("Крокодил", 12, "Река", "Грубая", False)
print(mammal1.info())
print(mammal1.make_sound())
print(reptile1.info())
print(reptile1.sunbathe())

zoo = Zoo_show()
print(zoo.show_info())
print(zoo.choose_ticket("Шоу с млекопитающими"))
print(zoo.choose_ticket("Шоу с пресмыкающимися"))
print(zoo.choose_ticket("Шоу с птицами"))