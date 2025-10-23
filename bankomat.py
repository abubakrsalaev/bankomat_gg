import csv
from logging import Manager

from lk import add_money, manager_bank


def send_sms(phone:str,message:str):

    with open("csv.sms", "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([phone,message])

    def create_card():
        seria = input("nomer karti:")
        password = input("parol:")
        owner = input("imya:")
        phone = input("phone:")

        try:
            with open("csv", "r", encoding="utf-8", newline="") as f:
                reader = csv.reader(f)
                for i in reader:
                    if i[0] == seria:
                        print("karta s takim nomerom est")
                        return
                    if i[4] == phone:
                        print("karta s takim telefonom est")
                        return
        except FileNotFoundError:
            pass

        with open("csv", "a", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow([seria,password,owner,"0",phone])

        send_sms(phone, f"karta {seria} sozdana na imya {owner}")
        print("karta sozdana")



    def view_balance():
        seria = input("nomer karti:")
        password = input("parol:")

        with open("csv", "r", encoding="utf-8", newline=" ") as f:
            r = csv.reader(f)
            for i in r:
                if i[0] == seria and  i[1] == password:
                    print("balanc:", i[3])
                    send_sms(i[4], f"balanc karti: {seria}: {i[3]}")
                    return
        print("oshibka vhoda")

    def get_money():
        seria = input("nomer karti:")
        password = input("parol:")
        amount = int(input("summa:"))

        data = []
        ok = False

        with open("csv", "r", encoding="utf-8", newline=" ") as f:
            r = csv.reader(f)
            for i in r:
                if i[0] == seria and i[1] == password:
                    i[3] == str(int(i[3]) + amount)
                    send_sms(i[4], f"zachislenie {amount}. balanc {i[3]}")
                    print("dengi zachisleni")
                    ok = True
                data.append(i)

        if ok:
            with open("csv", "w", encoding="utf-8", newline=" ") as f:
                writer = csv.writer(f)
                writer.writerows(data)
        else:
            print("oshibka vhoda")

    def manager_bank():
        date = dict[str,list[str]]
        while True:
            kod = input("1. sozdat kartu \n 2.proverit balanc \n 3.snyat dengi \n 4.popolint kartu \n 5. vihod")
            c = input("vash vibor")

            if c == "1":
                create_card()
            if c == "2":
                view_balance()
            if c == "3":
                get_money()
            if c == "4":
                add_money()
            if c == "5":
                print("vihod")


if __name__ == '__main__':
    manager_bank()

