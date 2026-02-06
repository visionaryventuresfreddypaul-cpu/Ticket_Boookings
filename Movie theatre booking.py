capacity =350
remaining_seats = capacity
total_bookings =0
tickets_sold = 0
rejected_bookings = 0
while remaining_seats >0:
    tickets = int(input("Enter number of tickets(0 to exit):"))
    if tickets ==0:
        break
    if tickets < 1 or tickets > 15:
        print("BOOKING REJECTED -Invalid tickets count")
        rejected_bookings +=1
        continue
    if tickets > remaining_seats:
        print("BOOKING REJECTED- Not enough seats")
        rejected_bookings+=1
        continue
    valid= True
    for _ in range(tickets):
        age = int(input("Enter age:"))
        if age< 12:
            valid = False
            continue
        if not valid:
            print("BOOKING REJECTED- Age restriction")
            rejected_bookings+=1
            continue
        remaining_seats-= tickets
        tickets_sold+= tickets
        total_bookings +=1
        print(f"BOOKING CONFIRMED- {tickets} tickets")
print ("\nFinal Report:")
print("\nTotal Bookings:", total_bookings)
print("Total Tickets Sold:",tickets_sold)
print("Rejected Bookings:",rejected_bookings)
print("Remaining Seats:",remaining_seats)
