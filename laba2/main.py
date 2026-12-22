from tabulate import tabulate

from lab_python_oop import Bicycle, Car, Truck, Vehicle

COMMON_SETTER_CHECKS = [
    ("model_name", "Новая модель"),
    ("model_name", "   "),
    ("average_speed", 25),
    ("average_speed", -5),
    ("passengers", 1),
    ("passengers", 100),
]

MOTOR_SETTER_CHECKS = [
    ("consumption_per_100km", 9.5),
    ("consumption_per_100km", 0),
    ("tank_volume", 70),
    ("tank_volume", 99999),
]


def read_distance():
    while True:
        text = input("Расстояние, км: ").strip().replace(",", ".")
        try:
            distance = float(text)
            Vehicle.check_distance(distance)
        except ValueError:
            print("Введите неотрицательное число, например 120 или 7.5.")
        else:
            return distance


def print_table(rows):
    print(tabulate(rows, headers=("Член класса", "Значение"), tablefmt="grid", disable_numparse=True))


def get_common_rows(vehicle, distance):
    return [
        ("get_type_name()", vehicle.get_type_name()),
        ("model_name", vehicle.model_name),
        ("average_speed, км/ч", vehicle.average_speed),
        ("passengers", vehicle.passengers),
        (f"get_fuel_consumption({distance:g}), л", round(vehicle.get_fuel_consumption(distance), 2)),
        (f"get_travel_time({distance:g}), ч", round(vehicle.get_travel_time(distance), 2)),
    ]


def get_motor_rows(vehicle):
    return [
        ("consumption_per_100km, л", vehicle.consumption_per_100km),
        ("tank_volume, л", vehicle.tank_volume),
        ("get_cruising_range(), км", round(vehicle.get_cruising_range(), 2)),
    ]


def try_set(vehicle, attribute, value):
    try:
        setattr(vehicle, attribute, value)
    except (TypeError, ValueError) as error:
        print(f"  {attribute} = {value!r}: отклонено. {error}")
    else:
        print(f"  {attribute} = {value!r}: принято")


def demo_setters(vehicle, checks):
    print("\nРабота сеттеров:")
    for attribute, value in checks:
        try_set(vehicle, attribute, value)
    print("\nОбъект после изменений:")
    print(vehicle)


def demo_bicycle(distance):
    bicycle = Bicycle("Stels Navigator", 18, 0, gear_count=21, rest_minutes=15)
    print()
    print(bicycle)
    print_table(get_common_rows(bicycle, distance) + [
        ("gear_count", bicycle.gear_count),
        ("rest_minutes, мин", bicycle.rest_minutes),
        (f"get_rest_count({distance:g})", bicycle.get_rest_count(distance)),
    ])
    demo_setters(bicycle, COMMON_SETTER_CHECKS + [
        ("gear_count", 7),
        ("gear_count", 0),
        ("rest_minutes", 10),
        ("rest_minutes", -1),
    ])


def demo_car(distance):
    car = Car("Lada Vesta", 90, 3, 7.5, 50, "седан")
    print()
    print(car)
    print_table(get_common_rows(car, distance) + get_motor_rows(car) + [
        ("body_type", car.body_type),
        (f"get_fuel_per_person({distance:g}), л", round(car.get_fuel_per_person(distance), 2)),
    ])
    demo_setters(car, COMMON_SETTER_CHECKS + MOTOR_SETTER_CHECKS + [
        ("body_type", "универсал"),
        ("body_type", "танк"),
    ])


def demo_truck(distance):
    truck = Truck("КамАЗ 5490", 80, 1, 28, 600, load_capacity=20, cargo_weight=10)
    print()
    print(truck)
    print_table(get_common_rows(truck, distance) + get_motor_rows(truck) + [
        ("load_capacity, т", truck.load_capacity),
        ("cargo_weight, т", truck.cargo_weight),
        (f"get_travel_time({distance:g}, 2), ч", round(truck.get_travel_time(distance, 2), 2)),
    ])

    print("\nРабота с грузом:")
    truck.load_cargo(5)
    print(f"  load_cargo(5): груз {truck.cargo_weight} т, "
          f"расход {truck.get_fuel_consumption(distance):.2f} л")
    try:
        truck.load_cargo(100)
    except ValueError as error:
        print(f"  load_cargo(100): отклонено. {error}")
    unloaded_weight = truck.unload_cargo()
    print(f"  unload_cargo(): выгружено {unloaded_weight} т, "
          f"расход {truck.get_fuel_consumption(distance):.2f} л")

    demo_setters(truck, COMMON_SETTER_CHECKS + MOTOR_SETTER_CHECKS + [
        ("load_capacity", 25),
        ("load_capacity", 500),
        ("cargo_weight", 12),
        ("cargo_weight", 30),
    ])


DEMOS = {
    "1": ("велосипед", demo_bicycle),
    "2": ("автомобиль", demo_car),
    "3": ("грузовик", demo_truck),
}


def main():
    while True:
        print("\nВыберите тип объекта для демонстрации:")
        for key, (title, _) in DEMOS.items():
            print(f"  {key} - {title}")
        print("  0 - выход")

        choice = input("Ваш выбор: ").strip()
        if choice == "0":
            break
        if choice not in DEMOS:
            print("Такого пункта нет, попробуйте ещё раз.")
            continue
        title, demo_function = DEMOS[choice]
        distance = read_distance()
        demo_function(distance)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nРабота завершена.")
