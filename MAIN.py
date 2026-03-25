# # 1-----------------------------------------------------------------------------------------------------
# parol = input("1. Parol: ")
# i = 0
# yangi = ""
# while i < len(parol):
#     if not parol[i].isdigit():
#         yangi += parol[i]
#     i += 1
# print(yangi)
#
#
# # 2-----------------------------------------------------------------------------------------------------
# matn = input("2. Matn: ")
# i = 0
# natija = ""
# while i < len(matn) and i < 10:
#     natija += matn[i]
#     i += 1
# print(natija)
#
#
# # 3-----------------------------------------------------------------------------------------------------
# ism = input("3. Ism: ")
# i = 0
# toza = ""
# while i < len(ism):
#     if not ism[i].isdigit():
#         toza += ism[i]
#     i += 1
# print(toza)
#
#
# # 4-----------------------------------------------------------------------------------------------------
# matn = input("4. Matn: ")
# i = 0
# natija = ""
# while i < len(matn):
#     if matn[i] != " ":
#         natija += matn[i].lower()
#     i += 1
# print(natija)
#
#
# # 5-----------------------------------------------------------------------------------------------------
# matn = input("5. Matn: ")
# i = 0
# unli = "aeiouAEIOU"
# natija = ""
# while i < len(matn):
#     if matn[i] in unli:
#         natija += matn[i]
#     i += 1
# print(natija)
#
#
# # 6-----------------------------------------------------------------------------------------------------
# soz = input("6. So'z: ")
# i = 0
# natija = ""
# while i < len(soz):
#     if i < len(soz)-1 and soz[i] == "a" and soz[i+1] == "b":
#         natija += "#"
#         i += 2
#     else:
#         natija += soz[i]
#         i += 1
# print(natija)
#
#
# # 7-----------------------------------------------------------------------------------------------------
# matn = input("7. Raqamli matn: ")
# i = 0
# hammasi_raqam = True
#
# while i < len(matn):
#     if not matn[i].isdigit():
#         hammasi_raqam = False
#         break
#     i += 1
#
# if hammasi_raqam:
#     i = len(matn) - 1
#     teskari = ""
#     while i >= 0:
#         teskari += matn[i]
#         i -= 1
#     print(teskari)
# else:
#     print("Matn faqat raqam emas")
#
#
# # 8-----------------------------------------------------------------------------------------------------
# soz = input("8. So'z: ")
# i = 0
# natija = ""
# orta = len(soz) // 2
#
# while i < len(soz):
#     if i != orta:
#         natija += soz[i]
#     i += 1
#
# print(natija)
#
#
# # 9-----------------------------------------------------------------------------------------------------
# ism = input("9. Ism: ")
# if len(ism) > 0 and ism[-1] == "a":
#     i = 0
#     natija = ""
#     while i < len(ism):
#         natija += ism[i].lower()
#         i += 1
#     print(natija)
# else:
#     print(ism)
#
#
# # 10-----------------------------------------------------------------------------------------------------
# matn = input("10. Matn: ")
# i = 0
# natija = ""
#
# while i < len(matn):
#     j = 0
#     bor = False
#     while j < len(natija):
#         if matn[i] == natija[j]:
#             bor = True
#             break
#         j += 1
#     if not bor:
#         natija += matn[i]
#     i += 1
#
# print(natija)
#
#
# # 11------------------------------------------------------------------------------------------------------
# soz = input("11. So'z: ")
# unli = "aeiouAEIOU"
# i = 0
# faqat_unli = True
#
# while i < len(soz):
#     if soz[i] not in unli:
#         faqat_unli = False
#         break
#     i += 1
#
# if faqat_unli:
#     i = 0
#     natija = ""
#     while i < len(soz):
#         natija += soz[i].upper()
#         i += 1
#     print(natija)
# else:
#     print(soz)