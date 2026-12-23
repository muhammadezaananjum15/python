# print("hello this is the line in python")

# a = 89 

# if a > 100 :
#     print("a is less than 100")
# else :
#     print("a is greater than or equal to 100")


# number1 = int(input("enter your first number:"))
# number2 = int(input("enter your second number:"))

# if number1 > number2:
#     print("number1 is greater than number2")
# elif number2 > number1:
#     print("number2 is greater than number1")
# else:
#     print("number1 is equal to number2")

# gender = input("enter your gender as in character (M/F):")
# if gender == "M" or gender == "m":
#     print("Good morning sir")
# elif gender == "F" or gender == "f":
#     print("Good morning maam")
# else:
#     print("idk ur gender bro plz write it in correct format")
 

# number = int(input("enter your number:"))

# if number % 2 == 0:
#     print("the number is even")
# else:
#     print ("the number is odd")


# a = range (1,101,1)
# for i in a:
#         print(i)



# tab = int(input("enter the number for which you want to print the table:"))

# for i in range(tab,tab * 10 + 1,tab):
#     print(i)



# n = int(input("enter the number :"))

# for i in range (n,0,-1):
#     print(i)


# n = int(input("enter the number :"))
# for i in range (1,n+1):
#     if i == 18:
#         break
#     print(i)


# n = int (input ("which number factors you want to know: "))

# for i in range (1,n+1):
#     if n%i == 0:
#         print(i)


            
# n = int (input ("which number factors you want to know: "))
# sum = 0
# for i in range (1,n):
#     if n%i == 0:
#         sum = sum + i
# if sum == n:
#     print("the number is perfect")
# else:
#     print("the number is not perfect")

# ======================================================

# n = int(input("enter the number:"))
# count = 0
# for i in range (1,n+1):
#     if n%i == 0:
#         count = count + 1
#         print (count)
# this is the false code bcz you does not have to print(count) in the loop you have to print it outside the loop)

# n = int(input("enter the number:"))

# count = 0

# for i in range(1, n+1):
#     if n % i == 0:
#         count = count + 1

# if count == 2:
#     print("the number is prime")
# else:
#     print("the number is not prime")


# a = "MUHAMMADEZAAN"

# print(a[::-1])

# reverse looping in string

# a = "MUHAMMADEZAAN"
# for i in range(len(a)-1,-1,-1):
#     print(a[i])



#  a = "MUHAMMADEZAAN"
# b = ""
#  for i in range(len(a)-1,-1,-1):
#      print(a[i])




# a = input("enter your string:")

# char = 0
# dig = 0
# spec = 0

#isalpha() is used to check whether the character is an alphabet or not.
#isdigit() is used to check whether the character is a digit or not.

# for i in a:
#     if i.isalpha():
#         char += 1
#     elif i.isdigit():
#         dig += 1
#     else:
#         spec += 1

# print("Number of characters:", char)
# print("Number of digits:", dig)
# print("Number of special characters:", spec)
