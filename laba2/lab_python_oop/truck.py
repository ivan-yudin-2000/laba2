from lab_python_oop.motor_vehicle import MotorVehicle


class Truck(MotorVehicle):
    MAX_SPEED = 130.0
    MAX_PASSENGERS = 2
    MAX_LOAD_CAPACITY = 60.0
    EXTRA_CONSUMPTION_PER_TON = 1.5
    UNLOADING_HOURS = 0.5

    def __init__(self, model_name, average_speed, passengers, consumption_per_100km, tank_volume,
                 load_capacity, cargo_weight=0.0):
        super().__init__(model_name, average_speed, passengers, consumption_per_100km, tank_volume)
        self.__cargo_weight = 0.0
        self.load_capacity = load_capacity
        self.cargo_weight = cargo_weight

    def __str__(self):
        return f"{super().__str__()}, грузоподъёмность {self.load_capacity} т, груз {self.cargo_weight} т"

    @property
    def load_capacity(self):
        return self.__load_capacity

    @load_capacity.setter
    def load_capacity(self, value):
        self._check_number(value, "Грузоподъёмность")
        if not 0 < value <= self.MAX_LOAD_CAPACITY:
            raise ValueError(f"Грузоподъёмность должна быть в пределах (0; {self.MAX_LOAD_CAPACITY}] т")
        if value < self.cargo_weight:
            raise ValueError("Грузоподъёмность не может быть меньше массы текущего груза")
        self.__load_capacity = value

    @property
    def cargo_weight(self):
        return self.__cargo_weight

    @cargo_weight.setter
    def cargo_weight(self, value):
        self._check_number(value, "Масса груза")
        if not 0 <= value <= self.load_capacity:
            raise ValueError(f"Масса груза должна быть от 0 до {self.load_capacity} т")
        self.__cargo_weight = value

    def get_type_name(self):
        return "Грузовик"

    def get_fuel_consumption(self, distance):
        cargo_fuel = distance * self.EXTRA_CONSUMPTION_PER_TON * self.cargo_weight / 100
        return super().get_fuel_consumption(distance) + cargo_fuel

    def get_travel_time(self, distance, unloading_stops=0):
        self._check_integer(unloading_stops, "Число разгрузок")
        if unloading_stops < 0:
            raise ValueError("Число разгрузок не может быть отрицательным")
        return super().get_travel_time(distance) + unloading_stops * self.UNLOADING_HOURS

    def load_cargo(self, weight):
        self._check_number(weight, "Масса догружаемого груза")
        if weight <= 0:
            raise ValueError("Масса догружаемого груза должна быть больше нуля")
        self.cargo_weight += weight

    def unload_cargo(self):
        unloaded_weight = self.cargo_weight
        self.cargo_weight = 0.0
        return unloaded_weight
