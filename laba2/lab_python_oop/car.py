from lab_python_oop.motor_vehicle import MotorVehicle


class Car(MotorVehicle):
    MAX_SPEED = 250.0
    MAX_PASSENGERS = 8
    BODY_TYPES = ("седан", "хэтчбек", "универсал", "кроссовер", "минивэн")

    def __init__(self, model_name, average_speed, passengers, consumption_per_100km, tank_volume, body_type):
        super().__init__(model_name, average_speed, passengers, consumption_per_100km, tank_volume)
        self.body_type = body_type

    def __str__(self):
        return f"{super().__str__()}, кузов {self.body_type}"

    @property
    def body_type(self):
        return self.__body_type

    @body_type.setter
    def body_type(self, value):
        if value not in self.BODY_TYPES:
            raise ValueError(f"Тип кузова должен быть одним из: {', '.join(self.BODY_TYPES)}")
        self.__body_type = value

    def get_type_name(self):
        return "Автомобиль"

    def get_fuel_per_person(self, distance):
        return self.get_fuel_consumption(distance) / (self.passengers + 1)
