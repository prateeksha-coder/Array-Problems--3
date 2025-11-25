# Write a program to find the maximum consecutive 1’s in an array of 1’s and 0’s.

def getmaxlength(a, a_size):

    counter = 0
    maxones = 0

    for i in range(0, a_size):
   

   # if we find a 0 then resett the counter 
        if (a[i] !=1):
            counter = 0

  # if we find 1 then increasent our counter then update the maxones
        else: 
     # increase count
            counter += 1
            maxones = max(maxones, counter)

    return maxones

a = [1,1,5,5,1,0,1,0,1,1,1,1]
a_size = len(a)

print("max 1's : ",getmaxlength(a, a_size))