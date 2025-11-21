class Card:
    def __init__(self,ower,seria,balans,password):
        self.ower=ower
        self.seria=seria
        self.phone=""
        self.balans=balans
        self.password=password

class ATM:
    def __init__(self,bank):
        self.bank=bank
        self.card=[]

    def kartaqosh(self):
        ower=input("karta egasi")
        seria=input("seria")
        balans=int(input('balans'))
        password=input("pasword")
        if len(seria)==16 and len(password)==4:
            c1 = Card(ower, seria, balans, password)
            self.card.append(c1)
            print("karta muvofaqiyatli qo'shildi")
        else:
            print("malumot xato")
    def del_karta(self):
        kard=input("o'chirmoqchi bo'lgan karta raqamini kiriting")
        for item in self.card:
            if item.seria==kard:
                self.card.remove(item)
                print("karta o'chirildi")
                return
        else:
            print("bunday karta yo'q")

    def view_card(self):
        karta=input("karta raqam kiriting")
        pin=input("pin kiriting")
        for item in self.card:
            if item.seria==karta and item.password==pin:
                print(f" seria:{item.seria} \negasi:{item.ower}\nbalans:{item.balans} \npin:{item.password}")
            else:
                print("kartamalumotlar topilmadi")
    def sms_card(self):
        karta = input("karta raqam kiriting")
        pin = input("pin kiriting")
        for item in self.card:
            if item.seria==karta and item .password==pin:
                if item.phone=="":
                    telraqam=input("telefon raqam kiriting")
                    item.phone=telraqam
                    print(" xizmat ulandi")
                else:
                    print("sms allaqachon ulangan")
                    return
            else:
                print("pin kod yoki karta raqam xato")

    def pulchiq_card(self):
        karta = input("karta raqam kiriting")
        pin = input("pin kiriting")
        for item in self.card:
            if item.seria==karta and item .password==pin:
                miqdor=int(input("'qancha pul yechmoqchisiz"))
                kamissiya = int(miqdor * 0.01)
                jami = miqdor + kamissiya
                if item.balans>miqdor:
                    item.balans-=jami
                    print(f"{miqdor}so'm yechildi\n{kamissiya}so'mkamissiya\n{item.balans}so'm qoldi")
                else:
                    print("mablag' yetarli emas")
                    return
            else:
                print("krtaraqam yoki pin xaaro")
    def pulkir_card(self):
        karta = input("karta raqam kiriting")
        pin = input("pin kiriting")
        for item in self.card:
            if item.seria==karta and item .password==pin:
                miqdor=int(input("'qancha pul kiritmoqchisiz"))
                kamissiya = int(miqdor * 0.01)
                jami=miqdor-kamissiya
                item.balans+=jami
                print(f"{miqdor}so'm qo'shildi\n{kamissiya}so'mkamissiya\ntushaadigan summa{jami}\n{item.balans}so'm qoldi")
                return
            else:
                print("karta yoki pin xato")
    def balans(self):
        karta = input("karta malumot")
        pin=input("pin")
        for item in self.card:
            if item.seria==karta and item .password==pin:
                print(f"balans:{item.balans}")
            else:
                print("karta malumotlar xato")
    def pasword(self):
        karta = input("karta malumot")
        pin=input("pin")
        for item in self.card:
            if item.seria==karta and item.password==pin:
                yangipin=input("yangi pin kiriting")
                if len(yangipin)!=4:
                    print("pin 4ta raqamdan iborat bolishi kerak")
                    return
                item.password=yangipin
                print("muvofaqiyatli ozgartirildi")
                return
            print("pin yoki kartaraqam xato")

def atm():
    atm=ATM("NBU")
    while True:
        kod=input("1.karta qoshish\n2.kartamalumotlarni korish\n3.balans\n4.pul yechish\n5.pul kiritish\n6.sms xizmatini ulash\n7.pin o'zgartirish\n8.kartani o'chirish\n9.chiqish")
        if kod=="1":
            atm.kartaqosh()
        elif kod=="2":
            atm.view_card()
        elif kod=="3":
            atm.balans()
        elif kod=="4":
            atm.pulchiq_card()
        elif kod=="5":
            atm.pulkir_card()
        elif kod =="6":
            atm.sms_card()
        elif kod=="7":
            atm.pasword()
        elif kod=="8":
            atm.del_karta()
        elif kod=="9":
            break
        else:
            print("ko'rastilganlaridan birini kiriting")
atm()






