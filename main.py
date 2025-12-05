# 1.
#  class Hayvon:
#     def harakat(self):
#         return f"birinchi hayvon:Qush va ikkinchisi:Baliq"
# hayvon1=Hayvon()
# print(hayvon1.harakat())

# class Qush(Hayvon):
#     def qushni_harakati(self):
#         return f"qushning harakati:35 km/h"
# qush1=Qush()
# print(qush1.qushni_harakati())

# class Baliq(Hayvon):
#     def baliqni_harakati(self):
#         return f"baliqning harakati:45 km/h"
# baliq1=Baliq()
# print(baliq1.baliqni_harakati())
# 2.
# class Texnika:
#     def texnikalar(self):
#         return f"birinchi texnika:Telefon, ikkinchi texniki:Kompyuter"
# tech1=Texnika()
# print(tech1.texnikalar())

# class Telefon(Texnika):
#     def ishlash(self):
#         return f"Telefonning ishi qo'ngiroq qilish va qabul qilish, SMS/xabar yozish, GPS, Media va hokazo"
# tel1=Telefon()
# print(tel1.ishlash())

# class Kompyuter(Texnika):
#     def ishlash(self):
#         return f"Kompyuterning ishi ma'lumotlarni qayta ishlash, dasturlarni ishlatish, saqlash, internetga ulanish va hokazo"
# komp1=Kompyuter()
# print(komp1.ishlash())
# 3.
# class Oquvchi:
#     def xohish(self):
#         return f"Oquvchi qayerdadir o'qishni xohlayapdi:1-variant:Talabada o'qish, 2-variant:Maktabda o'qish"
# oqu1=Oquvchi()
# print(oqu1.xohish())

# class Talaba_oquvchisi(Oquvchi):
#     def oqish(self):
#         return f"Bu o'quvchi Talabada o'qishni tanladi"
# talaba1=Talaba_oquvchisi()
# print(talaba1.oqish())

# class Maktab_oquvchisi(Oquvchi):
#     def oqish(self):
#         return f"Bu o'quvchi Maktabda o'qishni tanladi"
# makt1=Maktab_oquvchisi()
# print(makt1.oqish())
# 4.
# class Meva:
#     def something(self):
#         return f"Ikki xil meva tanlasa bo'ladi,birinchisi:Olma, ikkinchisi:Banan"
# meva1=Meva()
# print(meva1.something())

# class Olma(Meva):
#     def tami(self):
#         return f"Olmaning ta'mi shirin,shirin-nordon,nordon bo'ladi!"
# olma1=Olma()
# print(olma1.tami())

# class Banan(Meva):
#     def tami(self):
#         return f"Bananning ta'mi juda shirin bo'ladi!"
# olma1=Banan()
# print(olma1.tami())
# 5.
# class Ota:
#     def ism(self):
#         return f"Otaning vazifasi otalik"
# ota1=Ota()
# print(ota1.ism())

# class Bola(Ota):
#     def ism(self):
#         return f"Bolaning vazifasi bolalik"