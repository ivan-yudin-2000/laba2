import math

from lab_python_oop.vehicle import Vehicle


class Bicycle(Vehicle):
    MAX_SPEED = 60.0
    MAX_PASSENGERS = 1
    MAX_GEAR_COUNT = 33
    MAX_REST_MINUTES = 120
    REST_INTERVAL_KM = 20

    def __init__(self, model_name, average_speed, passengers, gear_count, rest_minutes):
        super().__init__(model_name, average_speed, passengers)
        self.gear_count = gear_count
        self.rest_minutes = rest_minutes

    def __str__(self):
        return (
            f"{super().__str__()}, передач {self.gear_count}, "
            f"остановка {self.rest_minutes} мин каждые {self.REST_INTERVAL_KM} км"
        )

    @property
    def gear_count(self):
        return self.__gear_count

    @gear_count.setter
    def gear_count(self, value):
        self._check_integer(value, "Число передач")
        if not 1 <= value <= self.MAX_GEAR_COUNT:
            raise ValueError(f"Число передач должно быть от 1 до {self.MAX_GEAR_COUNT}")
        self.__gear_count = value

    @property
    def rest_minutes(self):
        return self.__rest_minutes

    @rest_minutes.setter
    def rest_minutes(self, value):
        self._check_number(value, "Длительность остановки")
        if not 0 <= value <= self.MAX_REST_MINUTES:
            raise ValueError(f"Длительность остановки должна быть от 0 до {self.MAX_REST_MINUTES} мин")
        self.__rest_minutes = value

    def get_type_name(self):
        return "Велосипед"

    def get_fuel_consumption(self, distance):
        self.check_distance(distance)
        return 0.0

    def get_rest_count(self, distance):
        self.check_distance(distance)
        return max(math.ceil(distance / self.REST_INTERVAL_KM) - 1, 0)

    def get_travel_time(self, distance):
        rest_hours = self.get_rest_count(distance) * self.rest_minutes / 60
        return super().get_travel_time(distance) + rest_hours
