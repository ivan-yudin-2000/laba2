import unittest

from lab_python_oop import Bicycle, Car, MotorVehicle, Truck, Vehicle


def make_bicycle():
    return Bicycle("Тестовый велосипед", 20, 0, gear_count=7, rest_minutes=30)


def make_car():
    return Car("Тестовый автомобиль", 100, 3, 8, 40, "седан")


def make_truck(cargo_weight=10):
    return Truck("Тестовый грузовик", 80, 1, 30, 450, load_capacity=20, cargo_weight=cargo_weight)


class AbstractClassesTest(unittest.TestCase):
    def test_vehicle_is_abstract(self):
        with self.assertRaises(TypeError):
            Vehicle("Модель", 10, 0)

    def test_motor_vehicle_is_abstract(self):
        with self.assertRaises(TypeError):
            MotorVehicle("Модель", 10, 0, 5, 50)


class VehicleSettersTest(unittest.TestCase):
    def setUp(self):
        self.car = make_car()

    def test_valid_values_are_stored(self):
        self.car.model_name = "  Новая модель  "
        self.car.average_speed = 120
        self.car.passengers = 0
        self.assertEqual(self.car.model_name, "Новая модель")
        self.assertEqual(self.car.average_speed, 120)
        self.assertEqual(self.car.passengers, 0)

    def test_invalid_values_raise_value_error(self):
        invalid_values = [
            ("model_name", "   "),
            ("average_speed", 0),
            ("average_speed", -1),
            ("average_speed", Car.MAX_SPEED + 1),
            ("average_speed", float("nan")),
            ("passengers", -1),
            ("passengers", Car.MAX_PASSENGERS + 1),
        ]
        for attribute, value in invalid_values:
            with self.subTest(attribute=attribute, value=value):
                with self.assertRaises(ValueError):
                    setattr(self.car, attribute, value)

    def test_invalid_types_raise_type_error(self):
        invalid_values = [
            ("model_name", 123),
            ("average_speed", "быстро"),
            ("average_speed", True),
            ("passengers", 1.5),
            ("passengers", True),
        ]
        for attribute, value in invalid_values:
            with self.subTest(attribute=attribute, value=value):
                with self.assertRaises(TypeError):
                    setattr(self.car, attribute, value)

    def test_rejected_value_keeps_previous_one(self):
        with self.assertRaises(ValueError):
            self.car.average_speed = -1
        self.assertEqual(self.car.average_speed, 100)

    def test_subclass_limits_are_used(self):
        with self.assertRaises(ValueError):
            Bicycle("Модель", 100, 0, 1, 10)


class CommonBehaviourTest(unittest.TestCase):
    def setUp(self):
        self.vehicles = [make_bicycle(), make_car(), make_truck()]

    def test_instance_attributes_are_private(self):
        for vehicle in self.vehicles:
            for name in vars(vehicle):
                with self.subTest(vehicle=type(vehicle).__name__, attribute=name):
                    self.assertRegex(name, r"^_[A-Za-z]+__")

    def test_str_contains_type_and_model(self):
        for vehicle in self.vehicles:
            with self.subTest(vehicle=type(vehicle).__name__):
                self.assertIn(vehicle.get_type_name(), str(vehicle))
                self.assertIn(vehicle.model_name, str(vehicle))

    def test_invalid_distance_is_rejected(self):
        for vehicle in self.vehicles:
            for distance in (-1, float("inf"), float("nan")):
                with self.subTest(vehicle=type(vehicle).__name__, distance=distance):
                    with self.assertRaises(ValueError):
                        vehicle.get_fuel_consumption(distance)
                    with self.assertRaises(ValueError):
                        vehicle.get_travel_time(distance)

    def test_zero_distance(self):
        for vehicle in self.vehicles:
            with self.subTest(vehicle=type(vehicle).__name__):
                self.assertEqual(vehicle.get_fuel_consumption(0), 0)
                self.assertEqual(vehicle.get_travel_time(0), 0)


class BicycleTest(unittest.TestCase):
    def setUp(self):
        self.bicycle = make_bicycle()

    def test_fuel_consumption_is_zero(self):
        self.assertEqual(self.bicycle.get_fuel_consumption(100), 0)

    def test_rest_count(self):
        expected_rests = {0: 0, 10: 0, 20: 0, 21: 1, 40: 1, 41: 2}
        for distance, rests in expected_rests.items():
            with self.subTest(distance=distance):
                self.assertEqual(self.bicycle.get_rest_count(distance), rests)

    def test_travel_time_includes_rests(self):
        self.assertAlmostEqual(self.bicycle.get_travel_time(50), 3.5)

    def test_setter_limits(self):
        with self.assertRaises(ValueError):
            self.bicycle.gear_count = 0
        with self.assertRaises(ValueError):
            self.bicycle.rest_minutes = -1


class CarTest(unittest.TestCase):
    def setUp(self):
        self.car = make_car()

    def test_fuel_consumption_method_is_not_overridden(self):
        self.assertIs(Car.get_fuel_consumption, MotorVehicle.get_fuel_consumption)

    def test_fuel_consumption(self):
        self.assertAlmostEqual(self.car.get_fuel_consumption(150), 12)

    def test_travel_time(self):
        self.assertAlmostEqual(self.car.get_travel_time(250), 2.5)

    def test_fuel_per_person_counts_driver(self):
        self.assertAlmostEqual(self.car.get_fuel_per_person(100), 2)

    def test_cruising_range(self):
        self.assertAlmostEqual(self.car.get_cruising_range(), 500)

    def test_setter_limits(self):
        with self.assertRaises(ValueError):
            self.car.body_type = "танк"
        with self.assertRaises(ValueError):
            self.car.consumption_per_100km = 0
        with self.assertRaises(ValueError):
            self.car.tank_volume = 0


class TruckTest(unittest.TestCase):
    def setUp(self):
        self.truck = make_truck()

    def test_fuel_consumption_method_is_overridden(self):
        self.assertIsNot(Truck.get_fuel_consumption, MotorVehicle.get_fuel_consumption)

    def test_fuel_consumption_depends_on_cargo(self):
        self.assertAlmostEqual(make_truck(cargo_weight=0).get_fuel_consumption(100), 30)
        self.assertAlmostEqual(self.truck.get_fuel_consumption(100), 45)

    def test_cruising_range_uses_overridden_consumption(self):
        self.assertAlmostEqual(self.truck.get_cruising_range(), 1000)

    def test_travel_time_without_stops_matches_parent(self):
        self.assertAlmostEqual(self.truck.get_travel_time(160), 2)

    def test_travel_time_with_unloading_stops(self):
        self.assertAlmostEqual(self.truck.get_travel_time(160, 2), 3)

    def test_negative_unloading_stops_are_rejected(self):
        with self.assertRaises(ValueError):
            self.truck.get_travel_time(160, -1)

    def test_load_and_unload_cargo(self):
        self.truck.load_cargo(5)
        self.assertEqual(self.truck.cargo_weight, 15)
        self.assertEqual(self.truck.unload_cargo(), 15)
        self.assertEqual(self.truck.cargo_weight, 0)

    def test_overload_is_rejected(self):
        with self.assertRaises(ValueError):
            self.truck.load_cargo(11)
        self.assertEqual(self.truck.cargo_weight, 10)

    def test_load_cargo_requires_positive_weight(self):
        with self.assertRaises(ValueError):
            self.truck.load_cargo(0)

    def test_capacity_cannot_be_below_cargo(self):
        with self.assertRaises(ValueError):
            self.truck.load_capacity = 5
        self.assertEqual(self.truck.load_capacity, 20)

    def test_constructor_rejects_overload(self):
        with self.assertRaises(ValueError):
            make_truck(cargo_weight=21)


if __name__ == "__main__":
    unittest.main()
