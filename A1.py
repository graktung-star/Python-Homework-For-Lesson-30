class BMW:
    def start(self):
        print("BMW engine starts smoothly.")

    def speed(self):
        print("BMW top speed is 250 km/h.")


class Ferrari:
    def start(self):
        print("Ferrari engine roars to life.")

    def speed(self):
        print("Ferrari top speed is 340 km/h.")


def car_details(car):
    car.start()
    car.speed()

bmw = BMW()
ferrari = Ferrari()

car_details(bmw)
car_details(ferrari)