a=str(input("WOULD YOU LIKE A CAR OR A BIKE FOR THE RIDE: "))

if a.lower()=='car':
    choice=str(input("WOULD YOU LIKE TO GO WITH LAMBORGHINI OR FERRARI: "))

    if choice.lower()=='lamborghini':
        print("YOUR LAMBORGHINI IS ALL SET FOR THE RIDE.")
    elif choice.lower()=="ferrari":
        print("YOUR FERRARI IS ALL SET FOR THE RIDE.")
    else:
        print('INVALID CAR RIDE')    
elif a.lower()=='bike':
    choiceb=str(input("WOULD YOU LIKE TO GO WITH HAYABUSA OR DUKE: "))

    if choiceb.lower()=="hayabusa":
        print("YPUR HAYABUSA IS ALL SET FOR THE RIDE.") 
    elif choiceb.lower()=="duke":
        print("YOUR DUKE IS ALL SET FOR THE RIDE.")
    else:
        print("INVALID CHOICE")
else:
    print('INVALID VEHICAL CHOSEN!!')                           