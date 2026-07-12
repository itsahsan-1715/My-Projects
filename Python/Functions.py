# def find_greatest():
#     a,b,c,d=map(int,input("Enter Four numbers:").split())
#     if(a>b and a>c and a>d):
#         print("Greatest is A:",a)
#     elif(b>a and b>c and b>d):
#         print("Greatest is B:",b)
#     elif(c>a and c>b and c>d):
#         print("Greatest is C:",c)
#     else:
#         print("Greatest is D:",d)

# find_greatest( 
# )

# def sum_of_N(A):
#     if A==0:
#         return 0
#     return (A+(sum_of_N(A-1)))

# A= int(input("Enter the number:"))
# Sum=sum_of_N(A)
# print("Sum is:",Sum)


# def pattern(N): #5
#     for i in range(N+1):
#         while(i<=N):
#             print("*",end="")
#             i=i+1
#         print("")
# A= int(input("Enter the number:"))
# pattern(A)

# def pattern(N): #5
#     for i in range(1,N+1):
#         print("*"*i)
# A= int(input("Enter the number:"))
# pattern(A)


def pattern_recursion(A):
    if(A==0):
        return 
    print("*"*A)
    pattern_recursion(A-1)
    


A= int(input("Enter the number:"))
pattern_recursion(A)