while True:
    print("\n---ana menu---")
    print("1 - sepet indirimi hesaplama katmanı")
    print("2- sistem durum raporunu görüntüle")
    print("3- güvenli cıkış")
    
    secim = input("lütfen yapmak istediğiniz işlemin numarasını girin")

    if secim =="1":
        print("\n1 ri seçtiniz yani sepet tutarını  hesaplama")
        tutar=float(input("sepet tutarını girin:)"))
        if tutar >500:
            print(f"%10 indirim uygulandı ödenecek {tutar*0.90:.2f}TL")
        else:
            print(f"net ödenecek tutar :{tutar:.2f}TL")
    elif secim =="2":
        print("\örnek rapor  sistem raporu")
        print("mevcut sürüm: kod asistan-0.0.1")
        print("bellek durumu: ram kararlı | çekirdek motoru:aktif")
        print("depo engarsyonu : bulut bağlantısı hazır")

    elif secim =="3":
        print("\n güvencli cıkış protokolu devreye girdei")
        print("güvenli günler dileriz")
        break
else:
    print("\nhatalı seçim  girdiğiniz değer menü starndlarına uymuyor kardeşim git işeine ")
    print("\lütfen  yalnızca 1 , 2, veya 3  değerlerinden birini giriniz")
print("\n===PROGRAMDAN GÜVENLİ BİR ŞEKİLDE CIKIYOR BB== ")

            
