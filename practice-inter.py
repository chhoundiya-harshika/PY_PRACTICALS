# # even odd
# num=9
# if num%2==0:
#     print("Even")
# else:
#     print("odd")

# #swap without using 3rd var
# a=10
# b=20
# a,b=b,a
# print(a)
# print(b)

# #reverse a tring
# text="python"
# text1=text[::-1]
# print("reverse:",text1)

# #factorial
# num=int(input("Enter a number:"))
# fact=1
# for i in range(1,num+1):
#     fact*=i
# print(fact)

# #prime number

# num=int(input("enter a number:"))
# if num<=1:
#     print("Not a prime no")
# for i in range(2,int(num**0.5)+1):
#     if num%i==0:
#         print("Not prime")
#     else:
#         print("prime")

# #largest element in an array

# arr=[5,10,15,20,25]
# largest=arr[0]
# for i in arr:
#     if i<=largest:
#         largest=i
# print(largest)

#shifting the elements
arr=[5,10,15,20,25]
p=2
p=p%len(arr)
lef_shift = arr[p:]+arr[:p]
right_shift = arr[-p:]+arr[:-p]
print("left shifting:", lef_shift)
print("right shifting:", right_shift)