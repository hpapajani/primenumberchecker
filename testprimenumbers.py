num = 10000000

while True:
    fac = 2
    while fac < num/2:
        if num % fac == 0:
            #If true, num is not prime, so move on to next number
            break
        elif fac + 1 >= num/2:
            # If factor is the last one before max potential, and so far we think it's prime, then print the number and move on to the next
            print(num)
            break
        else:
            # If potential factor is not a factor and it is not max, move on to next factor
            fac +=1
            
    num +=1
    
        
        
            
