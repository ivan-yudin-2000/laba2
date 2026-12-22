import math
from abc import ABC, abstractmethod


class Vehicle(ABC):
    MAX_SPEED = 300.0
    MAX_PASSENGERS = 50

    def __init__(self, model_name, average_speed, passengers):
        self.model_name = model_name
        self.average_speed = average_speed
        self.passengers = passengers

    def __str__(self):
        return (
            f"{self.get_type_name()} «{self.model_name}»: "
            f"средняя скорость {self.average_speed} км/ч, "
            f"пассажиров {self.passengers}"
        )

    @property
    def model_name(self):
        return self.__model_name

    @model_name.setter
    def model_name(self, value):
        if not isinstance(value, str):
            raise TypeError("Название модели должно быть строкой")
        if not value.strip():
            raise ValueError("Название модели не может быть пустым")
        self.__model_name = value.strip()

    @property
    def average_speed(self):
        return self.__average_speed

    @average_speed.setter
    def average_speed(self, value):
        self._check_number(value, "Средняя скорость")
        if not 0 < value <= self.MAX_SPEED:
            raise ValueError(f"Средняя скорость должна быть в пределах (0; {self.MAX_SPEED}] км/ч")
        self.__average_speed = value

    @property
    def passengers(self):
        return self.__passengers

    @passengers.setter
    def passengers(self, value):
        self._check_integer(value, "Число пассажиров")
        if not 0 <= value <= self.MAX_PASSENGERS:
            raise ValueError(f"Число пассажиров должно быть от 0 до {self.MAX_PASSENGERS}")
        self.__passengers = value

    @abstractmethod
    def get_type_name(self):
        pass

    @abstractmethod
    def get_fuel_consumption(self, distance):
        pass

    def get_travel_time(self, distance):
        self.check_distance(distance)
        return distance / self.average_speed

    @classmethod
    def check_distance(cls, distance):
        cls._check_number(distance, "Расстояние")
        if distance < 0:
            raise ValueError("Расстояние не может быть отрицательным")

    @staticmethod
    def _check_number(value, name):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{name}: ожидается число")
        if not math.isfinite(value):
            raise ValueError(f"{name}: значение должно быть конечным")

    @staticmethod
    def _check_integer(value, name):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"{name}: ожидается целое число")
