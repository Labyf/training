# from typing import MappingView
#
# a = 123123
# a1 = int(21123123)
# b = 1.3
# c = "asdasdasd"
# "", 'c'
# str1 = "it's"
# str2 = '"it"'
#
# l = list()
# l = []
#
# def print_hi(name):
#     # Use a breakpoint in the code line below to debug your script.
#     print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.
#
# class ItemView(MappingView):
#     def print_hi(self):
#         pass
#
# # Press the green button in the gutter to run the script.
# if __name__ == '__main__':
#     print_hi('PyCharm')
#
# # See PyCharm help at https://www.jetbrains.com/help/pycharm/
#
#
# for i in []:
#     pass
#
# while True:
#     print_hi('PyCharm')
import string

# for i in list1:
#     if i % 2 == 0:
#         j += 1
#     elif i % 3 == 0:
#         pass
#     else:
#         pass
#
# i = 4
# while i > 0:
#     print(list1[i])
#     i -= 1
#     # if i == -1000:
#     #     break
#
# # print(j)
#
# def plus(var1, var2, var3=0, *args, **kwargs):
#
#     c = var1 + var2 + var3
#     # for e in args:
#     #     c += e
#     for e in kwargs.values():
#         c += e
#     return c
#
# plus(1,2)

list1 = [1,2,3,4,6,8,10,11,1203]
def summ(lst):
    a = 0
    for e in lst:
        a += e
    print(a)
summ(list1)

def privet(name):
    print(f"Здравствуйте, о великий {name}!")

privet("Леша")

dict1 = {"Иван": [3, 4, 5, 3, 5], "Дмитрий": [5, 5, 5, 3, 4], "Андрей": [2, 5, 3, 3, 5]}
def average_bal(dct):
    for k, v in dct.items():
        average = sum(v) / len (v)
        print(f"{k} {average}")
average_bal(dict1)
