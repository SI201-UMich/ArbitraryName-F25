# SI 201 HW4
# Your name:  
# Your student id:
# Your email:
# Who or what you worked with on this homework (including generative AI like ChatGPT):
# If you worked with generative AI also add a statement for how you used it.  
# e.g.: 
# Asked Chatgpt hints for debugging and suggesting the general sturcture of the code

# --- ARGUMENTS & EXPECTED RETURN VALUES PROVIDED --- #
# --- SEE INSTRUCTIONS FOR FULL DETAILS ON METHOD IMPLEMENTATION --- #

import unittest


class Traveler:
    def __init__(self, name, provider_id=None, credits=15):
        '''
        ARGUMENTS: 
            self: the current object

            name: a string representing a traveler's name

            provider_id: integer representing ID of the travel provider the traveler works for (default = None)

            credits: integer showing how many credits the traveler currently has

            trip_history: a list of dictionaries which stores a traveler's history of trip requests successfully booked 

        
        RETURNS: None
        '''
        self.name = name
        self.provider_id = provider_id
        self.credits = credits
        self.trip_history = []


    def __str__(self):
        '''
        ARGUMENTS: 
            self: the current object

        RETURNS: a string
        '''
        return f'My name is {self.name}, and I have {self.credits} credits in my account'


    def add_credits(self, credits):
        '''
        ARGUMENTS: 
            self: the current object

            credits: an integer showing how many credits to add to the traveler's account
            
        RETURNS: a float
        '''
        self.credits += credits


    def book_trip(self, travel_provider_obj, trip_request):
        '''
        ARGUMENTS: 
            self: the current Traveler object

            travel_provider_obj: the TravelProvider object through which we are booking the trip 

            trip_request: a nested dictionary -> KEYS - Trip objects; VALUES - another dictionary with keys of num_seats (Integer) and first_class (Boolean)

        RETURNS: a Boolean value (True or False)
        '''
        trip_cost = 0.0
        for trip in trip_request:
            trip_cost += travel_provider_obj.calculate_trip_cost(trip, trip_request[trip]['num_seats'], trip_request[trip]['first_class'], self)

        if trip_cost > self.credits:
            return False
        
        processed = travel_provider_obj.process_trip_request(trip_request)

        if processed:
            travel_provider_obj.accept_payment(trip_cost)
            self.credits -= trip_cost
            new_trip = {}
            new_trip['provider_name'] = travel_provider_obj.name
            new_trip['total_cost'] = trip_cost
            new_trip['travel'] = trip_request
            self.trip_history.append(new_trip)
            return True
        
        return False
    
    def view_trip_history(self):
        '''
        ARGUMENTS:
            self: the current Traveler object

        RETURNS:
            A string formatted with the traveler's trip history.
            Each trip shows the provider name, total cost, and
            all requested trips (trip type, number of seats, 
            and first class status). If no trips are found, 
            returns a message indicating no trip history.
        '''
        if len(self.trip_history) == 0:
            return f"Trip history for {self.name}:\n\nNo trips booked yet."

        history_str = f"Trip history for {self.name}:\n\n"

        for i, trip_entry in enumerate(self.trip_history, start=1):
            history_str += f"Trip {i}\n"
            history_str += f"Provider: {trip_entry['provider_name']}\n"
            history_str += f"Total Cost: {trip_entry['total_cost']}\n"

            for trip_obj, details in trip_entry["travel"].items():
                if details["first_class"]:
                    first_class_status = "Yes"
                else:
                    first_class_status = "No"
                history_str += (
                    f"{trip_obj.type}: "
                    f"(Number of Seats: {details['num_seats']}, First Class: {first_class_status})\n"
                )

            history_str += "\n"

        return history_str.strip()



class Trip:
    def __init__(self, type, price):
        ''' 
        ARGUMENTS: 
            self: the current object

            name: a string representing the type of the trip that can be booked

            price: a float representing the price per seat of a trip type

        RETURNS: None
        '''
        self.type = type
        self.price = price

    def __str__(self):
        ''' 
        ARGUMENTS: 
            self: the current object

        RETURNS: a string
        '''
        return f"{self.type} costs ${self.price} per seat"


class TravelProvider:
    def __init__(self, name, provider_id, income=0):
        ''' 
        ARGUMENTS: 
            self: the current object

            name: a string representing the name of the trip

            provider_id: an integer representing the ID of the travel provider (used for travelers who are also employees to track who they work for)

            income: a float representing the income the travel provider has collected

            capacity: a dictionary which holds the Trip objects as the keys 
            and the available number of seats for that trip type from this travel provider as the value

        RETURNS: None
        '''
        self.name = name
        self.provider_id = provider_id
        self.income = income
        self.capacity = {}

    
    def __str__(self):
        '''
        ARGUMENTS: 
            self: the current object

        RETURNS: a string
        '''
        return f"Hello we are {self.name}. This is our current income: {self.income}"

    
    def accept_payment(self, amount):
        '''
        ARGUMENTS: 
            self: the current object

            amount: total cost of a trip request (as a float) added to the travel provider's income

        RETURNS: a float
        '''
        self.income += amount

    
    def calculate_trip_cost(self, trip_obj, num_seats, first_class, traveler_obj):
        '''
        ARGUMENTS: 
            self: the current object

            trip_obj: Trip object

            num_seats: number of seats (requested from trip)

            first_class: Boolean variable specifying if a first class trip request was made

            traveler_obj: Traveler object (the traveler who made a request)

        RETURNS: a float

        ***If a first class request is made, a 50% surcharge is added.***

        EXTRA CREDIT: If the traveler works for the travel provider, then they receive a 20% discount on the trip. They also still pay the 50% surcharge for first class requests before the discount is applied.
        '''
        trip_cost = trip_obj.price * num_seats

        if first_class:
            trip_cost *= 1.5
        
        if traveler_obj.provider_id is not None:
            if traveler_obj.provider_id == self.provider_id:
                trip_cost *= 0.8
        
        return trip_cost


    def add_seats(self, trip_obj, num_seats):
        ''' 
        ARGUMENTS: 
            self: the current object

            trip_obj: Trip object

            num_seats: number of seats (requested from trip)
        
        RETURNS: None
        '''
        if trip_obj not in self.capacity:
            self.capacity[trip_obj] = num_seats
        else:
            self.capacity[trip_obj] += num_seats


    def process_trip_request(self, trip_request):
        '''
        ARGUMENTS: 
            self: the current object

            trip_request: a nested dictionary -> KEYS: Trip objects; VALUES: another dictionary with keys of num_seats and first_class

        RETURNS: a Boolean value (True or False)
        '''
        for trip in trip_request:
            if trip not in self.capacity:
                return False
            if self.capacity[trip] < trip_request[trip]['num_seats']:
                return False
        
        for trip in trip_request:
            self.capacity[trip] -= trip_request[trip]['num_seats']
        
        return True


def main():
    pass


if __name__ == '__main__':
    unittest.main(verbosity=2)
    main()