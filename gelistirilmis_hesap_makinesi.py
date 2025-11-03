def top(a, b):
    return a+ b
def cık(a, b):
    return a- b
def carp(a, b):
    return a* b
def bol(a, b):
    return a/ b
def ust(a, b):
    return a ** b
def mod(a, b):
    return a % b
    

while True:


    print("   Menü")
    print("1.Toplama")
    print("2.Çıkarma")
    print("3.Çarpma")
    print("4.Bölme")
    print("5.Üst alma")
    print("6.Kalan bulma")
    print("7.Çıkış")

    secim = input("Lütfen bir işlem seçiniz:")

    if secim == "7":
        print("Programdan çıkılıyor...\nHoşçakalın.")
        break
    if secim in ["1","2","3","4"]:

        
        x = float(input("Lütfen ilk değerinizi giriniz: "))
        y = float(input("Lütfen ikinci değerinizi giriniz: "))
            
        if secim=="1": 
            print("Toplama işleminizin sonucu: ",top(x, y))
            input("Devam etmek için Enter'a basınız.")
        elif secim == "2":
            print("Çıkarma işleminizin sonucu: ",cık(x ,y))
            input("Devam etmek için Enter'a basınız.")
        elif secim == "3":
            print("Çarpma işleminizin sonucu: ",carp(x, y))
            input("Devam etmek için Enter'a basınız.")
        elif secim == "4":
            if y == 0:
                print("Hiç bir sayı 0'a bölünemez!")
                input("Devam etmek için Enter'a basınız.")
            else:
                print("Bölme işleminizin sonucu: ",bol(x,y))
                input("Devam etmek için Enter'a basınız.")
    elif secim == "5":
        c = float(input("Tabanı giriniz: "))
        d = float(input("Üstü giriniz: "))
        print("Üst alma işleminizin sonucu: ",ust(c, d))
        input("Devam etmek için Enter'a basınız.")
    elif secim == "6":
        e = float(input("Bölünecek sayıyı giriniz: "))
        f = float(input("Bölen sayıyı giriniz: "))
        if f == 0:
            print("Hiçbir sayı 0'a bölünemez!")
            input("Devam etmek için Enter'a basınız.")
        else:
            print(f"{e},sayısının {f},sayısına bölümünden kalan: ",mod(e, f))
            input("Devam etmek için Enter'a basınız.")
    else:
        print("Lütfen geçerli bir işlem seçiniz !")
        input("Devam etmek için Enter'a basınız.")

    
       