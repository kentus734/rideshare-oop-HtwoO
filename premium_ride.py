from base_ride import Ride

class PremiumRide(Ride):
    def __init__(self, distance_km: float) -> None:
        super().__init__(distance_km)
        self.__base_fare = 15.0 
        self.__per_km_rate = 8

    def calculate_fare(self):
        return self.__base_fare + (self.__per_km_rate * 3)

    def start_ride(self):
        print(f"Starting premium ride for {self.distance_km} km.")

    def complete_ride(self):
        print(f"=== VIP RECEIPT ===")
        print(f"Fare: PHP {self.calculate_fare():.2f}")
        print(f"Complementary snacks provided.")
        print(f"===================")

h = PremiumRide(5.0)
h.calculate_fare()
h.start_ride()
h.complete_ride()

