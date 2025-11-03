import threading
import itertools
import sys
import time
import pandas as pd
import pywhatkit as kit
from datetime import datetime

df = pd.read_excel("numbers.xlsx")

def spinner(stop_event):
    """وظيفة تعرض شاشة انتظار لحد ما العملية تخلص"""
    spin = itertools.cycle(['-', '/', '|', '\\'])
    while not stop_event.is_set():  # طول ما العملية شغالة
        sys.stdout.write(next(spin))
        sys.stdout.flush()
        time.sleep(0.1)
        sys.stdout.write("\b")  # امسح آخر رمز

def welcome_page():
    print('''
   __ __  _     __                 ____  __     __       __
  / // / (_)__ / /  ___ ___ _     / __/ / /    / /____ _/ /  ___ __    ____ __
 / _  / / (_-</ _ \/ _ `/  ' \   / _/  / /__  / __/ _ `/ _ \/ _ `/ |/|/ / // /
/_//_/ /_/___/_//_/\_,_/_/_/_/  /___/ /____/  \__/\_,_/_//_/\_,_/|__,__/\_, /
                                                                       /___/
>> Echnology.co
>> https://github.com/HishamEltahawy
''')

def long_task():
    welcome_page()

    print(f"Start Sending ... {datetime.now()}")
    for i, row in df.iterrows():
        try:
            number = f"+{row['number']}"  # international form +20
            message = str(row['message'])

            kit.sendwhatmsg_instantly(
                number, message, wait_time=20, tab_close=False
            )

            print(f"Done sending message to: {row['number']}")
            time.sleep(7)  # waiting time between every message

        except Exception as e:
            print(f"there is something wrong! {row['number']}: {e}")

def main():
    stop_event = threading.Event()

    # شغل الـ spinner في thread منفصل
    t = threading.Thread(target=spinner, args=(stop_event,))
    t.start()

    # نفذ العملية الطويلة
    long_task()

    # بعد ما العملية تخلص وقف الـ spinner
    stop_event.set()
    t.join()
    print("The Processing Done ✔️")

if __name__ == "__main__":
    main()
