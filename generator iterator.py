# # my_list = [10,20,30,40,50]
# # for i in my_list:
# #     print(i)
#
# # class iterator:
# #     def __init__(self,start,end):
# #       self.start = start
# #       self.end = end
# #
# #     def __iter__(self):
# #         return self
# #
# #     def __next__(self):
# #         if self.current >= self.end:
# #             raise StopIteration
# #         self.current += 1
# #         return self.current
# #
# # iter_obj = iterator(1, 10)
# #
# # for i in iter_obj:
# #     print(i)
#
# class iterator:
#     def __init__(self, start, end):
#         self.start = start
#         self.end = end
#         self.current = start  # current ni boshlang'ich holatda start ga tenglaymiz
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         if self.current >= self.end:
#             raise StopIteration
#         val = self.current
#         self.current += 1
#         return val
#
# # Sinov
# iter_obj = iterator(1, 10)
#
# for i in iter_obj:
#     print(i)
#
#
# def foo():
#    print"begin"


































