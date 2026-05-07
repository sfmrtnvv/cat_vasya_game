"""
Модуль содержит классы юнитов для игры.
Unit: Базовый абстрактный класс.
Character: Класс игрока с классами (воин, маг, охотник).
"""

from abc import ABC, abstractmethod


class Unit(ABC):
    """Абстрактный класс для всех существ в игре."""

    def __init__(self, strength, dexterity, constitution,
                 wisdom, intelligence, charisma):
        # Инициализация базовых характеристик
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.wisdom = wisdom
        self.intelligence = intelligence
        self.charisma = charisma

        # Атрибуты для магии (Модуль 3)
        self.spells = []
        self.mana = 0

    @abstractmethod
    def calculate_max_health(self):
        """Расчёт максимального здоровья."""
        pass

    @abstractmethod
    def calculate_damage(self):
        """Расчёт базового урона."""
        pass

    @abstractmethod
    def calculate_defense(self):
        """Расчёт защиты."""
        pass

    def add_spell(self, spell):
        """Добавляет заклинание в список доступных."""
        self.spells.append(spell)

    def cast_spell(self, index):
        """
        Применяет заклинание по индексу.
        Возвращает урон. Проверяет наличие маны и индекс.
        """
        if not (0 <= index < len(self.spells)):
            raise IndexError("Неверный индекс заклинания")

        spell = self.spells[index]

        if self.mana < spell.mana_cost:
            raise ValueError("Недостаточно маны для применения заклинания")

        self.mana -= spell.mana_cost
        return spell.cast()


class Character(Unit):
    """
    Класс персонажа.
    Поддерживает три класса: warrior, mage, hunter.
    """

    VALID_CLASSES = ('warrior', 'mage', 'hunter')

    def __init__(self, strength, dexterity, constitution,
                 wisdom, intelligence, charisma, character_class):
        # Валидация игрового класса
        if character_class not in self.VALID_CLASSES:
            raise ValueError(
                f"Некорректный класс: {character_class}. "
                f"Доступные: {self.VALID_CLASSES}"
            )

        super().__init__(
            strength, dexterity, constitution,
            wisdom, intelligence, charisma
        )

        self.character_class = character_class

        # Расчёт характеристик при создании
        self.max_health = self.calculate_max_health()
        self.current_health = self.max_health
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()

        # Расчёт маны (Модуль 3)
        self.max_mana = self.calculate_max_mana()
        self.mana = self.max_mana  # Текущая мана = максимальной

    def calculate_max_health(self):
        """
        Формула: телосложение * 10 + сила / 2
        """
        return int(self.constitution * 10 + self.strength / 2)

    def calculate_max_mana(self):
        """Расчёт максимальной маны в зависимости от класса."""
        if self.character_class == 'warrior':
            return int(self.intelligence + self.strength / 2)
        elif self.character_class == 'mage':
            return int(self.intelligence * 3 + self.wisdom)
        elif self.character_class == 'hunter':
            return int(self.dexterity * 1.5 + self.wisdom / 2)
        return 0

    def calculate_damage(self):
        """Расчёт урона в зависимости от класса."""
        if self.character_class == 'warrior':
            # Сила * 2.2 + телосложение / 3
            return int(self.strength * 2.2 + self.constitution / 3)
        elif self.character_class == 'mage':
            # Интеллект * 2.5 + мудрость / 2
            return int(self.intelligence * 2.5 + self.wisdom / 2)
        elif self.character_class == 'hunter':
            # Ловкость * 1.9 + сила / 3
            return int(self.dexterity * 1.9 + self.strength / 3)
        return 0

    def calculate_defense(self):
        """Расчёт защиты в зависимости от класса."""
        if self.character_class == 'warrior':
            # Телосложение * 1.8 + сила / 4
            return int(self.constitution * 1.8 + self.strength / 4)
        elif self.character_class == 'mage':
            # Мудрость * 1.3 + интеллект / 6
            return int(self.wisdom * 1.3 + self.intelligence / 6)
        elif self.character_class == 'hunter':
            # Ловкость * 1.6 + телосложение / 5
            return int(self.dexterity * 1.6 + self.constitution / 5)
        return 0