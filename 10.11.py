# def main():
#     last_update_id = None
#     while True:
#         updates = get_updates(offset=last_update_id)
#         for update in updates:
#             message = update['message']
#             chat_id = message['chat']['id']
#             text = message.get('text', '')
#             send_message(chat_id, f"Siz yozdingiz: {text}")
#             last_update_id = update['update_id'] + 1
#             if text in ['1','2','3','4','5','6','7','8','9','0']:
#                 send_message(chat_id, f"{text}: {int(text)**(int(text))}")
#         time.sleep(1)




























