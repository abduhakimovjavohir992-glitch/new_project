# # def faqat_musbat(func):
# #     def wrapper(*args, **kwargs):
# #         natija = func(*args, **kwargs)
# #         if isinstance(natija, (int, float)):
# #             return natija if natija > 0 else 0
# #         else:
# #             raise ValueError("Funksiya faqat son (int yoki float) qaytarishi kerak.")
# #     return wrapper
# # @faqat_musbat
# # def hisobla(x):
# #     return x * 2  # Bu yerda har qanday hisob-kitob bo'lishi mumkin
# #
# # print(hisobla(5))   # ➞ 10 (musbat, o‘zgarmasdan qaytariladi)
# # print(hisobla(-3))  # ➞ 0  (manfiy, 0 ga aylantirildi)
#
#
#
# from datetime import datetime
#
# def time_decorator(func):
#     def wrapper(*args, **kwargs):
#         start = datetime.now()
#         result = func(*args, **kwargs)
#         end = datetime.now()
#         print(f'Funksiya {(end - start).microseconds} mikrosekundda ishladi.')
#         return result
#     return wrapper
#
# @time_decorator
# def summa(*args):
#     total = 0
#     for a in args:
#         total += a
#     return total
#
#
# natija = summa(1, 2, 3, 4, 5)
# print("Natija:", natija)
