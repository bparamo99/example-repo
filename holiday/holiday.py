"""
This program will create a main function called holiday_cost to calculate
the total holiday cost for someone with three different cities as options
and will ask the user to input the number of nights they will stay in a
hotel and the number of days they will hire a car.

The main function called holiday_cost, will take three positional parameters:
num_nights, city_flight and rental_days to calculate the total
and display the answer in an easy-to read manner.
"""
# -----Functions----- #

# Create 3 functions to calculate the cost of the hotel based on
# the number of nights, the plane cost based on the city selected
# and the car rental based on the number of days the user will be
# hiring a car


def hotel_cost(num_nights):
    """
    This function calculates the total cost of the hotel stay based on the
    number of nights
    """
    price_per_night = 300
    return price_per_night * int(num_nights)


def plane_cost(city_flight):
    """
    This function calculates the total cost of flight based on the
   city selected by the user using an if statement
    """
    if city_flight == "tokyo":
        return 600
    elif city_flight == "monaco":
        return 800
    else:
        return 100


def car_rental_cost(rental_days):
    """
    This function calculates the total cost of car hiring based on the
    number of days the user decides to rent a car for
    """
    price_per_day_car = 90
    return price_per_day_car * int(rental_days)


# ------Lists------ #

# Create a list of three options of cities for the user to choose from

cities = ["tokyo", "monaco", "antwerp"]

# ------User's input------#

# Ask the user to pick a city from the list

city_flight = input("Please select a city you would like to visit, "
                    "options are tokyo, monaco or antwerp: ")

# Ask the user the number of night they will be staying at the hotel

num_nights = input("Please enter the number of nights "
                   "you will be staying in a hotel: ")

# Ask the user the number of days they will be hiring a car for

rental_days = input("Please enter the number of days you will be "
                    "hiring a car: ")


# ------Holiday Calculator------#


def holiday_cost(num_nights, rental_days, city_flight):
    """ This functions calculates the total cost of the holiday,
    by taking three arguments, num_nights, city_flight and
    rental_days.
    """
    return int(hotel_cost(num_nights)) + int(car_rental_cost(rental_days))
    + int(plane_cost(city_flight))


# Calculate the total price by adding up the number of nights, flight and
# car hiring price together

total_price = holiday_cost(num_nights, rental_days, city_flight)

# Print the total cost, and include the cost of the plane,
# hotel and car hiring

print(f"The total cost of your holiday is £{total_price}, "
      f"the price of the flight is £{plane_cost(city_flight)}, "
      f"the price of the hotel is £{hotel_cost(num_nights)} "
      f"and the total price for renting a car is "
      f"£{car_rental_cost(rental_days)}")
