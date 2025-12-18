# class Computer:
#     def __init__(self, brand, model, price):
#         self.brand = brand
#         self.model = model
#         self._price = None  # Encapsulation (private o'xshash)
#         self.set_price(price)
#
#     # Getter metodi
#     def get_price(self):
#         return self._price
#
#     # Setter metodi
#     def set_price(self, value):
#         if value < 0:
#             raise ValueError("Narx manfiy bo'lishi mumkin emas!")
#         self._price = value
#
#     # Dunder metod: Narx bo‘yicha solishtirish
#     def __gt__(self, other):
#         if not isinstance(other, Computer):
#             return NotImplemented
#         return self.get_price() > other.get_price()
#
#     # Dunder metod: Ob'ektni chiroyli ko‘rsatish
#     def __repr__(self):
#         return f"{self.__class__.__name__}(brand={self.brand}, model={self.model}, price={self.get_price()})"
#
#
# class Notebook(Computer):
#     pass
#
# class Monoblock(Computer):
#     pass
#
#
# class Factory:
#     total_factories = 0  # Klass darajasidagi atribut
#
#     def __init__(self, name):
#         self.name = name
#         self.products = []
#         Factory.total_factories += 1
#
#     def add_product(self, product):
#         if not isinstance(product, Computer):
#             raise TypeError("Faqat Computer ob'ekti qabul qilinadi.")
#         self.products.append(product)
#
#     def list_products(self):
#         return self.products
#
#     @classmethod
#     def get_total_factories(cls):
#         return cls.total_factories
#
#     # Bir nechta kompyuter ob'ektlari
#
#
# nb1 = Notebook("Lenovo", "ThinkPad", 900)
# nb2 = Notebook("HP", "EliteBook", 1100)
# mb1 = Monoblock("Dell", "Inspiron", 750)
# mb2 = Monoblock("Asus", "ZenOne", 650)
#
# # Zavodlar yaratish
# f1 = Factory("Toshkent Zavodi")
# f2 = Factory("Samarqand Zavodi")
#
# # Mahsulotlarni zavodlarga qo‘shish
# f1.add_product(nb1)
# f1.add_product(mb1)
#
# f2.add_product(nb2)
# f2.add_product(mb2)
#
# # Zavodlardagi mahsulotlarni ko‘rish
# print("F1 zavod mahsulotlari:")
# for product in f1.list_products():
#     print(product)
#
# print("\nF2 zavod mahsulotlari:")
# for product in f2.list_products():
#     print(product)
#
# # Zavodlar sonini ko‘rish
# print("\nJami zavodlar soni:", Factory.get_total_factories())
#
# # Kompyuterlar narxini solishtirish
# print("\nNotebook 2 > Notebook 1:", nb2 > nb1)  # True bo'lishi kerak
# print("Monoblock 2 > Monoblock 1:", mb2 > mb1)  # False bo'lishi kerak
#
# # Repr metodining natijasini tekshirish
# print("\nObyekt ko‘rinishi (repr):")
# print(nb1)
# print(mb2)
