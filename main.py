from base_ride import Ride
from driver_account import DriverAccount
from passenger import PassengerAccount
from premium_ride import PremiumRide
from standard_ride import StandardRide
from dispatcher import RideDispatcher



print("\n=== PRACTICAL 1 TEST ===\n")

# Driver rejects a 10-star rating
driver = DriverAccount("Kent Ruiz", "ZRC-679")
driver.add_rating(4.8)
print("Driver after valid rating:", driver.get_rating_info())

try:
    driver.add_rating(10.0)
except ValueError as e:
    print(f"PASS - Driver rejected 10-star rating: {e}")

# Passenger cannot top up negative money or pay without funds
passenger = PassengerAccount("De-R Candelaria")

try:
    passenger.top_up_wallet(-30.0)
except ValueError as e:
    print(f"PASS - Passenger blocked negative top-up: {e}")

try:
    passenger.pay_for_ride(150.0)
except ValueError as e:
    print(f"PASS - Passenger blocked payment without funds: {e}")

# Valid top-up and payment
passenger.top_up_wallet(200.0)
passenger.pay_for_ride(75.0)

print("\n=== PRACTICAL TEST 2 ===\n")

friday_night_queue = [
    StandardRide(4.0),
    PremiumRide(8.5),
    StandardRide(6.0),
]

dispatcher = RideDispatcher()
dispatcher.process_ride_queue(friday_night_queue)

