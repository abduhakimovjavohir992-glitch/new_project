# #
# # class TestTalaba(unittest.TestCase):
# #
# #     def setUp(self):
# #         self.talaba = Talaba("Ali", "Valiyev", 18)
# #         self.fan1 = Fan("Matematika")
# #
# #     def test_init(self):
# #         self.assertEqual(self.talaba.ism, "Ali")
# #         self.assertEqual(self.talaba.familiya, "Valiyev")
# #
# #
# #     def test_fanga_yozil(self):
# #         self.talaba.fanga_yozil(self.fan1)
# #         self.assertIn(self.fan1, self.talaba.fanlar)
# #
# #     def test_fanga_yozil_duplicate(self):
# #         self.talaba.fanga_yozil(self.fan1)
# #         self.assertEqual(len(self.talaba.fanlar), 1)
# #
# #     def test_remove_fan(self):
# #         self.assertNotIn(self.fan1, self.talaba.fanlar)
# #
# #     def test_get_info(self):
# #         self.talaba.fanga_yozil(self.fan1)
#
#
# # x = 10
# # y = 5
# #
# # if x > y:
# #     print("x katta")
# # else:
# #     print("y katta")
#
# # my_list = [1,2,3,4]
# # my_list.append(5)
# # print(my_list)
#
# # my_dict = {'name': 'ali','age': 25}
# # print(my_dict)
#
#
# # my_set = {1,2,3,4}
# # my_set = {1*2*3**4}
# # print(f"{1,2,3,4}" "{1*2*3**4}")
#
#
#
# import math
#
# result = math.sqrt(16)
# # result.append(19)
# print(result)
#
#
# import threading
# import time
#
# def print_message(message):
#     for i in range(3):
#         print(f"{message} - {i+1}")
#         time.sleep(1)
#
# # Threadlar yaratamiz
# thread1 = threading.Thread(target=print_message, args=("Salom, bu 1-thread",))
# thread2 = threading.Thread(target=print_message, args=("Salom, bu 2-thread",))
#
# # Threadlarni ishga tushiramiz
# thread1.start()
# thread2.start()
#
# # Barcha threadlar tugaguncha kutamiz
# thread1.join()
# thread2.join()
#
# print("Barcha threadlar tugadi.")
#
#
# from multiprocessing import Process
# import time
#
# def square_numbers(start, end):
#     for i in range(start, end):
#         print(f"{i}^2 = {i*i}")
#         time.sleep(0.5)
#
# if __name__ == "__main__":
#     # 0-5 va 5-10 oraliqlar uchun alohida processlar
#     p1 = Process(target=square_numbers, args=(0, 5))
#     p2 = Process(target=square_numbers, args=(5, 10))
#
#     p1.start()
#     p2.start()
#
#     p1.join()
#     p2.join()
#
#     print("Kvadratlar hisoblandi.")








# for i in range(1, 5):
#     with open(f"fayl{i}.txt", "w") as f:
#         for j in range(100000):
#             f.write(f"{j}-satir\n")
#
# import threading
#
# def fayl_oqish(nomi):
#     with open(nomi, "r") as f:
#         lines = f.readlines()
#         print(f"{nomi} - {len(lines)} ta satr")
#
# if __name__ == "__main__":
#     fayllar = ["fayl1.txt", "fayl2.txt", "fayl3.txt", "fayl4.txt"]
#
#     iplar = []
#     for fayl in fayllar:
#         t = threading.Thread(target=fayl_oqish, args=(fayl,))
#         t.start()
#         iplar.append(t)
#
#     for t in iplar:
#         t.join()
#
#     print("Multithreading bajardi.")































