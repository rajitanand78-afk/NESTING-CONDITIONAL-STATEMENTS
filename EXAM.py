medi=input('ENTER YOUR MEDICAL CAUSE (YES OR NO): ')

if medi.lower()=="yes":
    print("YOU ARE ALLOWED TO WRITE THE EXAM. ")
else:
    a=int(input("ENTER YOUR ATTENDENCE: "))
    if a>=75:

        b=str(input("ENTER YOUR BEHAVIOUR IN SCHOOL (DISCIPLINED OR NAUGHTY): "))

        if b.lower()=='disciplined':
            print('YOU ARE A GOOD STUDENT AND YOU CAN WRITE THE EXAM.')
        else:
            print("IMPROVE ON YOUR BEHAVIOUR.")
    
    else:
        print("YOUR ATTENDECE IS TOO LOW TALK TO THE PRINCIPAL!!")
    
                
