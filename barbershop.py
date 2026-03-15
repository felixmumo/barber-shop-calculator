#barber shop script to calculate the total cost of a haircut
#shampoo girls earns 10% of the total cost of a haircut
#barber earns 50% of the total cost of a haircut
#the rest of the money goes to the shop owner
hair_cut_cost = float(input("Enter the cost of a haircut: "))
print("The total cost of a haircut is Kshs: ", hair_cut_cost)
shampoo_girls_earnings = hair_cut_cost * 0.10
barber_earnings = hair_cut_cost * 0.50
shop_owner_earnings = hair_cut_cost - (shampoo_girls_earnings + barber_earnings)   
number_of_haircuts = int(input("Enter the number of haircuts: "))
total_shampoo_girls_earnings = shampoo_girls_earnings * number_of_haircuts
total_barber_earnings = barber_earnings * number_of_haircuts    
total_shop_owner_earnings = shop_owner_earnings * number_of_haircuts    
print("Shampoo girls earn Kshs: ", total_shampoo_girls_earnings)
print("Barber earns Kshs: ", total_barber_earnings)
print("Shop owner earns Kshs: ", total_shop_owner_earnings) 
