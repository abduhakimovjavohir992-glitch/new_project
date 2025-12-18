# class Computer:
#     def __init__(self, price):
#         # price atributini private qilamiz
#         self.__price = price
#
#     # Getter metod – price qiymatini olish
#     def get_price(self):
#         return self.__price
#
#     # Setter metod – yangi qiymat berish (manfiy emasligini tekshiradi)
#     def set_price(self, new_price):
#         if new_price < 0:
#             raise ValueError("Narx manfiy bo'lishi mumkin emas.")
#         self.__price = new_price
#
#
# # === Kodni tekshirish ===
# # Kompyuter obyektini yaratamiz
# comp = Computer(1200)
#
# # Narxni chiqaramiz (getter orqali)
# print("Boshlang'ich narx:", comp.get_price())
#
# # Narxni o'zgartiramiz (setter orqali)
# comp.set_price(1500)
# print("Yangi narx:", comp.get_price())
#
# # Manfiy qiymat berib ko‘ramiz (xatolik beradi)
# try:
#     comp.set_price(-500)
# except ValueError as e:
#     print("Xatolik:", e)
















































