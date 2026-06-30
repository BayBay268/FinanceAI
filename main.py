gelir = 0 
gider = 0 
while True:
    print('\n=========================')
    print("       FinanceAI")
    print("=========================")

    print("Bakiye:", gelir - gider, "TL")

    print("\n1 - Gelir Ekle")
    print("2 - Gider Ekle")
    print("3 - Bakiyeyi Göster")
    print("4 - Çıkış")

    secim = input("\nSeçimin: ")
    if secim == '1':
        miktar = int(input('Gelir miktarını gir: '))
        acıklama = input('Gelir açıklamasını gir: ')
        gelir = gelir + miktar 
    if secim == '2':
        miktar = int(input('Gider miktarını gir: '))
        acıklama = input('Gider açıklamasını gir: ')
        gider = gider + miktar

    if secim == "4":
        print("Görüşmek üzere!")
        break