# Question 65: MovieTicket Class with Constructor
# Question
# Create a MovieTicket class with a constructor accepting:
#    movie_name
#    theatre
#    seat_number
# Create three ticket objects.

class MovieTicket:
    def __init__(self, movie_name, theatre, seat_number):
        self.movie_name = movie_name
        self.theatre = theatre
        self.seat_number = seat_number

    def show_ticket(self):
        print(f"Movie: {self.movie_name} | Theatre: {self.theatre} | Seat:
{self.seat_number}")

ticket1 = MovieTicket("Inception", "PVR Orion", "A12")
ticket2 = MovieTicket("Interstellar", "INOX Mall of Mysore", "B05")
ticket3 = MovieTicket("Dune: Part Two", "DRC Cinemas", "C08")

ticket1.show_ticket()
ticket2.show_ticket()
ticket3.show_ticket()
