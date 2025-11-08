# задание 1
# def first(n):
#     print(n)
#     if n == 1:
#         return
#     return first(n-1)
# first(int(input("Введетие число n: \n")))

# задание 2
# def second(a, b):
#     if a<b:
#         return second(b, a)
#     print(b)
#     if a == b:
#         return
#     second(a, b+1)
# second(int(input("Введетие число A:\n")), int(input("Введетие число B:\n")))

# задание 3
# def third(n):
#     if n == 2:
#         return "Yes"
#     elif n < 2:
#         return "No"
#     return third(n/2)
# print(third(int(input("Введетие число n:\n"))))

# задание 4
# def F(n):
#     if n == 0:
#         return 0
#     elif n == 1 or n == 2:
#         return 1
#     return F(n-1) + F(n-2)
# print(F(int(input("Введите число:\n"))))