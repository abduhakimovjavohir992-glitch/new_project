# import threading
# import time
# import requests
#
# # 1
# def send_request(url):
#     try:
#         response = requests.get(url)
#         data = response.json()
#         title = data.get("title", "")[:25]  # sarlavhaning faqat bir qismini ko‘rsatamiz
#         print(f"Status:{response.status_code} | {url.split('/')[-2:]}\nTitle: {title}...")
#     except Exception as e:
#         print(f"Xatolik yuz berdi: {e}")
#
# # 2
# base_url = "https://jsonplaceholder.typicode.com"
# paths = ["/posts/1", "/posts/2", "/posts/3", "/posts/4", "/posts/5"]
# urls = [base_url + path for path in paths]
#
# # 3
# threads = []
# for url in urls:
#     t = threading.Thread(target=send_request, args=(url,))
#     threads.append(t)
#
# 4
# start = time.time()
#
#
# for t in threads:
#     t.start()
#
#
# for t in threads:
#     t.join()
#
# end = time.time()
#
# # 5.
# print(f"\nBarcha request'lar {end - start:.2f} soniyada tugadi ✅")





















