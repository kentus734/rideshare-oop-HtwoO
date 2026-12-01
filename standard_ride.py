from base_ride import Ride

class StandardRide(Ride):
    def __init__(self, distance_km: float) -> None:
        super().__init__(distance_km)
        self.distance_km = distance_km
        self.__base_rate = 5.00

    def calculate_fare(self):
        return self.__base_rate + (1.50 * self.distance_km)

    def start_ride(self):
        if self.is_completed:
            raise Exception("Ride has already been completed.")
        print("Ride started.")

    def complete_ride(self):
        if self.is_completed:
            raise Exception("Ride has already been completed.")
        self.is_completed = True
        fare = self.calculate_fare()
        print(f"Ride completed. Total fare: ₱{fare:.2f}")
