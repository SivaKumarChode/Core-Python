l=[1,2,3,"siva",True,4,5,6]
l2=["s","i","v","a"]

l3=[1,3,6,4,7,9,2,3,5]

print(l3)

l4=[]
# def removingDuplicates(l3):
    # l3.sort()
    # for i in range(len(l3)):
    #     if(l3[i] != l3[i-1]):
    #         l4.append(l3[i])
        
    # l3.sort()
#     for i in l3:
#         if i not in l4:
#            l4.append(i)
    
# removingDuplicates(l3)
# print(l4)


def reverseString(str):
    # rev=""
    # for i in str:
    #     rev = i+rev
    # if(rev == str):
    #     return "palindrome"
    # else:
    #     return "not palindrome"
    
    rev= str[::-1]
    print(rev)

reverseString("sivakumar chode")

def largestAndSmallest(num):
    largest=num[0]
    smallest=num[0]
    
    for i in num:
        if i > largest:
           largest=i
        elif i < smallest:
            smallest=i
    print(largest,smallest)
    
largestAndSmallest([1,2,3,3131313123,4,5,6,10,43,2342])