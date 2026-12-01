from base_ride import Ride

class RideDispatcher:
    def __init__(self, total_revenue):
        self.total_revenue = total_revenue

    def process_ride_queue(self, ride_list):
        for ride in ride_list:
            ride.start_ride()
            fare = ride.calculate_fare()
            self.total_revenue += fare
            ride.complete_ride()
        return self.total_revenue

