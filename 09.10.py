# import sqlite3
#
#
# conn = sqlite3 .connect('u11.db')
# curr = conn.cursor()
# a = curr.execute("SELECT * FROM main.compyuter;").fetchall()
# print(a)
# conn.close()
#
# class DBManager:
#
#
# def __init__(self, db_name="U11.db"):
#     self.db_name = db_name
#     self.conn = sqlite3.connect(db_name)
#
#
# def __enter__(self):
#     return self.conn.cursor()
#
#
# def __exit__(self, exc_type, exc_val, exc_tb):
#     if self.conn:
#         self.conn.close()
#
#
# with DBManager() as curr:
#     a = curr.execute("SELECT * FROM main.compyuter;").fetchall()
#     print(a)


#
# import sqlite3
#
# conn = sqlite3.connect('U11.db')
# curr = conn.cursor()
# a = curr.execute("SELECT * FROM main.compyuter;").fetchall()
# print(a)
# conn.close()
#
#
# class DBManager:
#     def __init__(self, db_name="U11.db"):
#         self.db_name = db_name
#         self.conn = sqlite3.connect(db_name)
#
#     def __enter__(self):
#         return self.conn.cursor()
#
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         if self.conn:
#             self.conn.close()


# with DBManager() as curr:
#     a = curr.execute("SELECT * FROM main.compyuter;").fetchall()
#     print(a)



# with DBManager() as curr:
#     a = curr.execute("SELECT * FROM main.compyuter;").fatchall()
#     print(a)
#
# with DBManager() as curr:
#    curr.execute('INSERT INTO compyuter (brand,model,year,price) VALUES ("acer","aspire6","2025",500')

   # # SELECT query with corrected fetchall()
   # with DBManager() as curr:
   #     a = curr.execute("SELECT * FROM main.compyuter;").fetchall()
   #     print(a)
   #
   # # INSERT query with corrected syntax
   # with DBManager() as curr:
   #     curr.execute(
   #         'INSERT INTO compyuter (brand, model, year, price) VALUES (?, ?, ?, ?)',
   #         ("acer", "aspire6", 2025, 500)
   #     )
        # 11import sqlite3

# conn = sqlite3.connect('U11.db')
# curr = conn.cursor()
# a = curr.execute("SELECT * FROM main.compyuter;").fetchall()
# print(a)
# conn.close()


class DBManager:
    def __init__(self, db_name="U11.db"):
        self.db_name = db_name
        self.conn = sqlite3.connect(db_name)

    def __enter__(self):
        return self.conn.cursor()

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.conn:
            self.conn.close()


with DBManager() as curr:
    a = curr.execute("SELECT * FROM main.compyuter;").fetchall()
    print(a)
