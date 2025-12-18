# # dictonary
# phone ={
#     'brand':'apple',
#     'model':'iphone16',
#     'price':1300,
#     'helth':90,
#     'xitoy':1600,
#     'brand':'samsung'
#
# }
# print(phone)

# car={
#     'brand':'chevrolet',
#     'model':'lacceti',
#     'price':4500
#
# }
# print(type(car.keys()))
# print(type(car.values()))
# new=list(car.keys())
# old=list(car.values())
# item_new=list(car.items())
# print(new)
# print(old)
# print(item_new)
#
# new=car.pop('price')
# boshqa=car.popitem()
# print(car)
# print(new)
# print(boshqa)
# print(car.get('models',"bunda lugat yoq"))
# print(car['price'])
# # car['color']='red'
# car['color']='gm'
# car.update({'models':'onix'})
# data=car['price']
# del car['brand']
# del car

# son=int(input('nechta mahsulot kerak:'))
# products=[]
# for i in range(son):
#   product=input(f'{i+1}-nomi')
#   if product in products:
#     print(f"{product} borku aytiz")
#   else:
#        product.append(product)
#
# print(products)
#
# karzinka={
#     'non':200,
#     'cola':4000,
#     'choy':10000,
#     'banan':220000,
#     'gosht':1100000
# }

# phone_dict={
#     'brand':'apple',
#     'price':1200,
#     'chp':['ekran qirilgan','']




# hone_dict={
#     "brand":"apple",
#     "price":1200,
#     "chp":['ekran qirilgan','yumks yegan',"rangi tanimas daraja"],
#     'change':('batraya','ekran','kamera qum')
# }
# print(hone_dict['chp'][1])
#
# shajara={
#     'bobo':{
#         'name':'ali',
#         'age':80,
#         'adres':'chorsu',
#         'farzan':['vali','sobir',{
#             'rus':'chp'
#         }]
#     }
# }
# # print(shajara['bobo']['adres'])
# print(shajara['bobo']['farzand'][2]['chp'])
# # jami=[]
# # jami.append(shajara)
# # print(jami)
#
# keys = ["a","b","c"]
# new_dict = dict.fromkeys(keys,3)
# print(new_dict) #{'a':'o','b':'o','a','o'}
# new_dict = dict.fromkeys(keys)
# print(new_dict)
#
# my_dict = {"a":1,"b":2} #kalit mavjud bolmasa yangi qiymat qoshadi
# value = my_dict.setdefault("abs",3)
# print(value)
# print(my_dict)
#
# value = my_dict.setdefault('a',10) #mavjud kalit bolsa qiymat ozgarmaydi
# print(value)
# print(my_dict)
#
# oquvchilar={
#     'otabek':5,
#      'asadbek':3,
#       'nodir':2,
#        'jovohir':2,
#
# }
# print(oquvchilar)
# oquvchilar.update()
#
# name=input('ismingiz')
# if name:
#      fam=input(f"{name}familyangiz:")
#      data=f"{name} {fam}"
#      print(data)
# else:
#     print("nega yozmading")

# age=int(input("yoshingiz"))
#
# if age<13:
#     print("sizga 14000 som")
# elif age<18:
#     print("sizga 18000 som")
# else:
#     print("sizga 22000 som")

# for i in range(5):
#     print("qadam:", i)

# yosh = 15
# if yosh >= 18:
#     print("siz balogat yoshidasz")
# else:
#     print("siz hali balogatga yetmagansiz")

# ball = 85
# if ball>=90:
#     print("a baho")
# elif ball>=70:
#   print("b baho")
# else:
#  print("c baho")

# uyga vazifa
# #1
# son = float(input("Son kiriting: "))
#
# if son > 0:
#     print("Musbat son")
# elif son < 0:
#     print("Manfiy son")
# else:
#     print("Bu nol")
# #2
# baho = int(input("Bahoni kiriting (0-100): "))
#
# if baho > 90:
#     print("A")
# elif baho >= 80:
#     print("B")
# elif baho >= 70:
#     print("C")
# elif baho >= 60:
#     print("D")
# else:
#     print("F")
#
# #3
# a = float(input("1-sonni kiriting: "))
# b = float(input("2-sonni kiriting: "))
# c = float(input("3-sonni kiriting: "))
#
# if a >= b and a >= c:
#     print("Eng katta son:", a)
# elif b >= a and b >= c:
#     print("Eng katta son:", b)
# else:
#     print("Eng katta son:", c)
#
# #4
# yil = int(input("Yilni kiriting: "))
#
# if (yil % 4 == 0 and yil % 100 != 0) or (yil % 400 == 0):
#     print("Kabisa yili")
# else:
#     print("Kabisa yili emas")
#
# #5
# parol = input("Parolni kiriting: ")
#
# if parol == "12345":
#     print("Xush kelibsiz!")
# else:
#     print("Noto'g'ri parol")
#
# #6
# son = int(input("Son kiriting: "))
#
# if son % 3 == 0 and son % 5 == 0:
#     print("3 va 5 ga bo'linadi")
# elif son % 3 == 0:
#     print("Faqat 3 ga bo'linadi")
# elif son % 5 == 0:
#     print("Faqat 5 ga bo'linadi")
# else:
#     print("Bo'linmaydi")
#
# yosh = int(input("yoshingizni kiriting:")) #if elif else ni ishlash
# if yosh<13:
#     print("bolalar uchun film.")
# elif yosh<18:
#     print("osmirlar uchun film.")
# else:
#     print("kattalar uchun film.")
#
#
# a = 33
# b = 200
# if a>b:print("a katta b dan") #if elsni ishlashi
#
# a = 33
# b = 200
# print("a") if a>b else print("b")

# darslar = ("english","tarix","matematika")
# for x in darslar:
#     print(x)

# fruits = ["apple","banan","cherry"]
# for x in fruits:
#     print(x)
#     if x =="banan":
#         break #toxtatib beradi
#
# ruits = ["apple", "banan", "cherry"]
# for x in fruits:
#     if x =="banan":
#     continue #tashlab otib ket
#         print(x)
#
#         break  # toxtatib beradi

# adj=["red","big","tasty"]
# fruits=["aplle","banan","cherry"]
#
# for x in adj:
#     for y in fruits:
#         print(x,y)

# i = 1
# while i<6:
#     print(i)
#     i += 1
#
# i = 1
# while i<6:
#     print(i)
#     if i ==3:
#         break
#         i += 1
#
#
# i = 0
# while i < 6:
#   i += 1
#   if i == 3:
#     continue
#          print(i)
#
# import random
#
# import random
#
# son = random.randint(1, 100) # 41
# while True:
#     user_answer=int(input("1,100 taxmin qiling:(0):")) # 77
#     if user_answer==0:
#         break
#     if son>user_answer:
#         print("Siz o'ylagandan kattaroq")
#     elif son<user_answer:
#         print("Siz oylagandan kichikroq")
#     else:
#         print(f"Topdingiz {son}        sizni javobiz {user_answer}")
#         break
#
# import random #ikkimartada topadi
#
# son = random.randint(1, 100) # 50
# while True:
#     user_answer=int(input("1,100 taxmin qiling:(0):")) # 30
#     if user_answer==0:
#         break
#     if user_answer>son:
#         belgi=user_answer-son
#         print(f"{belgi} ni ayiring aytganizdan")
#     elif son>user_answer:
#         belgi=son-user_answer
#         print(f"{belgi} ni qoshing aytganizga")
#     else:
#         print(f"Topdingiz {son}  {user_answer}")


# import random
#
# tomonlar=['left','center','right']
#
# while True:
#     varatar=random.choice(tomonlar) # left
#     user_answer=input(f"Varataga teping {tomonlar}(stop):") # right
#     if user_answer=='stop':
#         break
#     if not user_answer in tomonlar:
#         print(f"Faqat {tomonlar}larga teping ")
#         continue
#     print(f"Varata {varatar} tomonga sakramoqda")
#     print(f"Siz zarbangaiz {user_answer} tomonga tepdingiz")
#     if user_answer==varatar:
#         print("Negoal")
#     else:
#         print("Gaoal")









# 1 task bajarildi
# import random
#
# list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#
# i = 0
#
# while i < len(list1):
#     if list1[i] % 2 == 0:
#         print(list1[i])
#     i += # 1 task bajarildi
# # import random
# #
# # list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# #
# # i = 0
# #
# # while i < len(list1):
# #     if list1[i] % 2 == 0:
# #         print(list1[i])
# #     i += 1



#
#
# while True:
#
#     data = {}
#     key = 0
#     while True:
#         user = input("yozing")
#         if user == 'stop':
#             break
#         if user:
#             if user[0] in data:
#                 key += 1
#                 u = user[0]
#                 u += str(key)
#                 data[u] = user
#             else:
#                 data[user[0]] = user
#         else:
#             print("nega matn yozmading")
#     print(data)
#
# import random
# belgi=['+','-','*','//']
# while True:
#     son1=random.randint(1,100)
#     son2=random.randint(1,100)
#     amal=random.choice(belgi)
#
#
#     if amal=='+':
#         javob=son1+son2
#     elif amal=='-':
#          javob=son1-son2
#     elif amal == '*':
#         javob = son1*son2
#     elif amal == '//':
#         javob = son1 / son2
#
#
#         print(f"{son1}{amal}{son2}=?")
#         user_answer = input("javobni yoz(s):")
#         if user_answer == 'stop':
#             break
#
#
#         if int(user_answer)==javob:
#             print(f"javobingiz to'gri{user_answer}  {javob}")
#             print(f"{son1}{son2}={javob}")
#         else:
#             print(f"javobiz xato javob:{j




















