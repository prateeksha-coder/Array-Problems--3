# program to move the 0's to the end 

def pushzerotoend(a, a_size):

  # zero will hold position where non zero numbers should hold 
    zero = 0

  # non zero will iterate to find if the current number is zero or non zero 
    nonzero = 0

    while(nonzero!=a_size):
        if a[nonzero]!=0:
            a[nonzero],a[zero] = a[zero],a[nonzero]
            zero+=1
        nonzero+=1

# driver code
a = [1,0,3,6,0,0,0,2,355,0,72]
a_size = len(a)
print(a)
pushzerotoend(a, a_size)
print("array after pushing all zeros to the end of array:")
print(a)