
# password = "Программа"
# while password != "python123":
#     password = input("Введите пароль :")
# print("Доступ разрешено")


# for i in range(1,11):
#     print(i)

# i = 10 
# while i>= 1:
#     print(i)  
#     i -= 1

# i = input("соз жазыныз:") 
# for can in range(5):
#     print(i)
    
# name = "Абдуллах |"
# age = "возрость 20 |"
# height = " рост 1.78 |"
# is_student = False
# print("имя " + name,age,height,is_student)


# password = "python"
# while password != "12":
#     password = input("Введите пароль :")
# print("Доступ разрешен")

# number = int(input("сколько тебе лет:"))
# if number < 7 :
#      print("дошкольник")
# elif number <=7-17:
#      print("школьник")
# elif number <= 18-22:
#      print("студент")
# else:
#      print("взрослый")

# num = int(input("введтье число:"))
# for i in range(1, 11):
#    print(f"{num} x {i} = {num*i}")
 
# a = int(input("Введите количество купюр :"))
# b = int(input("Введите количество купюр :"))
# s = int(input("Введите количество купюр :"))
# total = a + b + s
# print("у вас обшая {total} сом.")

# # print(name,age,height,is_student)
# # input
# # name = input("Введите ваше имя: ")
# # print(f"Привет {name}")


# # age = int(input("Введите ваше возраст : "))
# # height = float(input("Введите ваш рост : "))


# print("Добро пожаловать в наш магазин!")
# name = input("Введите ваше имя: ")
# age = int(input("Введите ваш возраст: "))
# if age < 12:
#     print("Извини,", name, ", тебе должно быть 12 лет или больше.")
# else:
#     print("Вот наши товары:")
#     print("1. Шоколадка - 50 сом")
#     print("2. Газировка - 70 сом")
#     print("3. Чипсы - 100 сом")
#     total = 0
#     while True:
#         choice = input("Введите номер товара (или 's' чтобы закончить): ")
#         if choice == 's':
#             break
#         if choice == '1':
#             total += 50
#         elif choice == '2':
#             total += 70
#         elif choice == '3':
#             total += 100
#         elif name == "4": 
#             total -= 100
#         else:
#             print("Такого товара нет.")
#             # print(" у вас есть бонус 100")
#             continue
#         print("Товар добавлен!")
#     print("Итоговая сумма:", total, "сом")
#     print("Способ оплаты:")
#     print("1 - Наличные")
#     print("2 - Карта")
#     print("3 - бонусный карта?")
#     pay = input("Выберите способ: ")
#     if pay == '1':
#         print("Вы оплатили наличными.")
#     elif pay == '2':
#         print("Вы оплатили картой.")   
#     elif pay == '3':
#         print(" hgkfjhggj")
#     else:
#         print("Неверный вариант.")
#     print("Спасибо за покупку,", name + "!")
# a = 

# a = int(input("Выберите текст :"))
# b = int(input("проанализировать текст"))

# region = ["Bishkek", "Osh", "Karakol"]

# region.append("Naryn")
# region.remove("Osh")
# region.sort()
# print(region)

# nom = (10, 20, 30, 40)
# nom.remove(40)
# print(nom)

# nums = {1, 2, 3, 4, 4, 5}
# print(nums)

# user = {
#     "name": "Abdullah",
#     "age" : "20",
# }
# user ["age"] = 21
# user ["country"] = "Kyrgzstan"
# print(user)
# running = True
# a = 


# i = input("напишите называние папку :")

# try:
#     with open( i ,"r") as f:
#      print(f.read())
# except FileNotFoundError:
#     print("Файл не найден")


# with open("tj.txt", "w") as f:
#     f.write("Abdullah ")
# f = input("Ввыведите имя файла : ")
# try:
#     with open( f , "r") as fi:
#         print(fi.read())
# except FileNotFoundError:
#    print("Файл не найдено! Проверте имя файла!")
# while True:

#     print(f"1. Сложение (+)")
#     print(f"2. Вычитание (-)")
#     print(f"3. Умножение (*)")
#     print(f"4. Деление (/)")
#     print("5. Возведение в степень (**)")
#     print("6. Показать историю")
#     print("7. Выход")

#     k = int(input(" детвие : "))
    
    
    
    
    
#     if k == 6:
#         try:
#             f = open("tj.txt","r", encoding="utf-8")
#             print(f.read())
            
#         except:
#             print("История пуста")
#         continue
    
#     if k == 0:
#         print("Нелвзя на 0")

#     elif k == 1:
#         a = int(input("--->"))
#         b = int(input("--->"))
#         wl = "+"
        
#         res = a + b
#         print(f"{a} + {b} = {res}")
#     elif k == 2:
#         a = int(input("--->"))
#         b = int(input("--->"))
#         wl = "-"
#         res = a - b
#         print(f"{a} - {b} = {res}")
#     elif k == 3:
#         a = int(input("--->"))
#         b = int(input("--->"))
#         wl = "*"
#         res =  a * b
#         print(f"{a} * {b} = {res}")
#     elif k == 4:
#         a = int(input("--->"))
#         b = int(input("--->"))
#         wl = "/"
#         res = a / b
#         print(f"{a} / {b} = {res}")
#     elif k == 5:
#         a = int(input("--->"))
#         b = int(input("--->"))
#         wl = "**"
#         res = a ** b
#         print(f"{a} ** {b} = {res}")
#     elif k == 7:
#         print("Выход")
#         break

    
#     else:
#        print("") 
#        continue
    

#     with open("tj.txt", "a", encoding="utf-8") as f:
#         f.write(f"{a} {wl} {b} = {res}\n")  
#     f.close()
#     print("(запись добавлена в tj.txt)")

# def greet(name):
#     print(f"привет, {name}")
# greet("Абдуллах")

# def multiply (a , b):   
#     return a + b
# result =multiply(10,50)
# print(result)

# def total(*numbers):
#     return sum(numbers)
# print(total(5,10,15,20))

# def dan(**lll):
#     print(lll)
# dan(name="Абдуллах",
#      age=20,
#      country = "Кадамжай"
#      )

# square = lambda r: [r+r]
# print(square(12))

# def discount(price, percent=10 ):
#     return price - (price * percent /100 )

# print(discount(1000))
# print(discount(2000, 20))

# print("Добро пожаловать в магазин книг !")
# while True :
#     print("")
#     print("")
#     print("")
#     print("")