def make_greeter(greeting_word):      # Outer function (packs the lunchbox)
    def say_hi(name):                 # Inner function (carries the lunchbox)
        print(f"{greeting_word}, {name}!")
    return say_hi                     # Returns the inner function
 
morning_hi = make_greeter("Good morning")
evening_hi = make_greeter("Good evening")
 
morning_hi("Prasanna")   # Good morning, Prasanna!
evening_hi("Harshitha")  # Good evening, Harshitha!


#Restruant order

def restaurant(food):              
    def order(customer):           
        print(f"{customer} ordered {food}")
    return order                  

pizza_order = restaurant("Pizza")
burger_order = restaurant("Burger")

pizza_order("Brahma")
burger_order("Rahul")
#player score
def game_score():
    score = 0
    def increase_score():
        nonlocal score
        score += 10
        return score
    return increase_score
player = game_score()
print(player())
print(player())
print(player())

#hotel room booking
def hotel_booking():
    rooms_booked = 0
    def book_room():
        nonlocal rooms_booked
        rooms_booked += 1
        return rooms_booked
    return book_room
booking = hotel_booking()
print(booking())
print(booking())
print(booking())

#parcel trcaking
def parcel_tracker(tracking_id):
    def track(status):
        print(tracking_id,":",status)
    return track
parcel1 = parcel_tracker("PKG101")
parcel2 = parcel_tracker("PKG202")
parcel1("Shipped")
parcel2("Out for delivery")
parcel1("Delivered")