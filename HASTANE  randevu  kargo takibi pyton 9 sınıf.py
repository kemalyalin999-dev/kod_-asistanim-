import random
havuz2=("22 aralık 13.30 gel ","1 aralık 15.30 gel","5 aralık 12.00 gel","31 aralık  gel ")
havuz =("5 gün","bayramdan sonra gelcek","2 gün","3 gün","4 gün "," kargocu takla attı bütün  kargoları mahvetti sizin kargoyuda kırdı en kısa sürede para iadesi yapılacaktır ")
kullanıcı =int(input(" size nasıl yardımcı olabilirim 1 kargo takibi 2  hastane randüvü "))
if kullanıcı == 1:
    secilen =random.choice(havuz)
    print(secilen)
if kullanıcı ==2:
    secilen =random.choice(havuz2)
    print(secilen)
