from lab_python_oop.vehicle import Vehicle


class MotorVehicle(Vehicle):
    MAX_CONSUMPTION = 100.0
    MAX_TANK_VOLUME = 1500.0

    def __init__(self, model_name, average_speed, passengers, consumption_per_100km, tank_volume):
        super().__init__(model_name, average_speed, passengers)
        self.consumption_per_100km = consumption_per_100km
        self.tank_volume = tank_volume

    def __str__(self):
        return (
            f"{super().__str__()}, расход {self.consumption_per_100km} л/100 км, "
            f"бак {self.tank_volume} л"
        )

    @property
    def consumption_per_100km(self):
        return self.__consumption_per_100km

    @consumption_per_100km.setter
    def consumption_per_100km(self, value):
        self._check_number(value, "Расход топлива")
        if not 0 < value <= self.MAX_CONSUMPTION:
            raise ValueError(f"Расход топлива должен быть в пределах (0; {self.MAX_CONSUMPTION}] л/100 км")
        self.__consumption_per_100km = value

    @property
    def tank_volume(self):
        return self.__tank_volume

    @tank_volume.setter
    def tank_volume(self, value):
        self._check_number(value, "Объём бака")
        if not 0 < value <= self.MAX_TANK_VOLUME:
            raise ValueError(f"Объём бака должен быть в пределах (0; {self.MAX_TANK_VOLUME}] л")
        self.__tank_volume = value

    def get_fuel_consumption(self, distance):
        self.check_distance(distance)
        return distance * self.consumption_per_100km / 100

    def get_cruising_range(self):
        return self.tank_volume / self.get_fuel_consumption(100) * 100
