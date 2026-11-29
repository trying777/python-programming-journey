# Level 1 – Basic loops
# Q1. Print numbers from 1 to 10 using a for loop.
# for i in range(1,11):
#     print(i)

# Q2. Print numbers from 10 to 1 using a for loop.
# for i in range(11,0,-1):
#     print(i)

# Q3. Print all even numbers from 1 to 50.
# for i in range(2,51,2):
#     print(i)

# Q4. Print all odd numbers from 1 to 50.
# for i in range(1,51,2):
#     print(i)

# Q5. Print the multiplication table of a number entered by the user.
# mul=int(input("enter a number:"))
# for i in range(1,11):
#     print(mul,"X",i,"=",mul*i)

# Q6. Calculate the sum of numbers from 1 to 100.
# total=0
# for i in range(1,101):
#     total=total+i
# print(total)

# Q7. Print numbers from 1 to 10 using a while loop.
# num=1
# while num<=10:
#     print(num)
#     num=num+1

# Q8. Print numbers from 10 to 1 using a while loop.
# num=10
# while num>=1:
#     print(num)
#     num=num-1

# Q9. Calculate the sum of even numbers from 1 to 50.
# total=0
# for i in range(2,51,2):
#     total=total+i
# print(total)

# Q10. Count how many numbers are divisible by 5 between 1 and 100.
# count=0
# for i in range(1,101):
#    if i%5==0:
#       count=count+1  
# print(count)

# Level 2 – Intermediate loops
# Q1. Find the factorial of a number.
# num=int(input("enter a number:"))
# fact=1
# for i in range(1,num+1):
#     fact=i*fact
# print(fact)

# Q2. Count the number of digits in an integer.
# count=0
# num=int(input("enter a number:"))
# while num>0:
#     num=num//10
#     count=count+1
# print(count)

# Q3. Calculate the sum of digits of a number.
# total=0
# num=int(input("enter a number:"))
# while num>0:
#     digit=num%10
#     total=total+digit
#     num=num//10
# print(total)

# Q4. Reverse a number using a while loop.
# num=int(input("enter a number:"))
# reverse=0
# while num>0:
#     digit=num%10
#     reverse=reverse*10+digit
#     num=num//10
# print(reverse)

# Q5. Check whether a number is a palindrome.
# num=int(input("enter a number:"))
# original=num
# reverse=0
# while num>0:
#     digit=num%10
#     reverse=reverse*10+digit
#     num=num//10
# print(reverse)
# if original==reverse:
#     print("palindrome")
# else:
#     print("not palindrome")

# Q6. Check whether a number is prime.
# num=int(input("enter a number:"))
# if num<=1:
#     print("not a prime number")
# else:
#     for i in range(2,num):
#         if num%i==0:
#             print("not a prime number")
#             break
#     else:
#             print("prime number")

# Q7. Print all prime numbers between 1 and 100.
# for num in range(1,101):
#     if num>1:
#         for i in range(2,num):
#             if num%i==0:
#                 break
#         else:
#             print(num)

# for num in range(1,101):
#     if num<=1:
#         print(num,"not a prime number")
#     else:
#         is_prime=True

#         for i in range(2,num):
#             if num%i==0:
#                 is_prime=False

#         if is_prime:
#             print(num,"prime number")
#         else:
#             print(num,"not a prime number")

#Q8 Print the Fibonacci series up to n terms.
# num=int(input("enter a number:"))
# a=0
# b=1
# if num<=0:
#     print("enter a positive number")
# else:
#     for i in range(num):
#         c=a+b
#         print(a)
#         a=b
#         b=c

# Q9. Find the largest digit in a number.
# num=int(input("enter a number:"))
# largest=0
# while num>0:
#     last_digit=num%10
#     if last_digit>largest:
#         largest=last_digit
#     num=num//10
# print(largest)


# Q10. Check whether a number is an Armstrong number.
# num=int(input("enter a number:"))
# original=num
# length=len(str(num))
# total=0
# while num>0:
#     extract=num%10
#     powered=extract**length
#     num=num//10
#     total=total+powered
#     if total==original:
#         print("armstrong number")
#     else:
#         print("not a armstrong number")

# Level 3 – Nested loops and patterns
# Q1. Print a square star pattern of 5 rows and 5 columns.
# for i in range(1,6):
#     print("*"*5)

# for i in range(3):
#     for i in range(5):
#         print("*",end=" ")
#     print()

# Q2. Print a right-angled triangle star pattern.
# for i in range(6):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# Q3. Print an inverted right-angled triangle star pattern.
# for i in range(6,0,-1):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# Q4. Print this number pattern: 1 / 12 / 123 / 1234 / 12345.
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j, end=" ")
#     print()

# Q5. Print this pattern: 1 / 22 / 333 / 4444 / 55555.
for i in range(1,6):
    for j in range(i):
        print(i, end =" ")
    print()



    

