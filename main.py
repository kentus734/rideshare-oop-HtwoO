from base_ride import Ride
from driver_account import DriverAccount
from passenger import PassengerAccount

<<<<<<< HEAD
print("=== PRACTICAL 1 TEST ===")
print("Base class ready:", Ride.__name__)
=======
print("=== PRACTICAL 1 TEST ===")
>>>>>>> aedb2c783762fca062e5cfe907f26566ec29a486
S
<<<<<<< HEAD
# Driver rejects a 10-star rating
driver = DriverAccount("Alex Reyes", "ZRC-910")
driver.add_rating(4.8)
print("Driver after valid rating:", driver.get_rating_info())

try:
    driver.add_rating(10.0)
except ValueError as e:
    print(f"PASS - Driver rejected 10-star rating: {e}")

# Passenger cannot top up negative money or pay without funds
passenger = PassengerAccount("Sam Cruz")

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
print("Passenger balance left:", passenger.check_balance())





=======
# Driver rejects a 10-star rating
driver = DriverAccount("Alex Reyes", "ZRC-910")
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
print("Passenger balance left:", passenger.check_balance())





>>>>>>> aedb2c783762fca062e5cfe907f26566ec29a486