# Question 64: Printer Class and Object Identities
# Question
# Create a printer class and create three printer objects holding the details of printers such as print
# capacity, color/mono tone, type of printer:
#    printer1
#    printer2
#    printer3
# Display their object identities.

class Printer:
    def __init__(self, print_capacity, tone, printer_type):
        self.print_capacity = print_capacity
        self.tone = tone
        self.printer_type = printer_type

    def display_details(self):
        print(f"Capacity: {self.print_capacity} ppm | Tone: {self.tone} |
Type: {self.printer_type} | ID: {id(self)}")

printer1 = Printer(20, "Mono", "Laser")
printer2 = Printer(15, "Color", "Inkjet")
printer3 = Printer(35, "Color", "Laser")

printer1.display_details()
printer2.display_details()
printer3.display_details()
