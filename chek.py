mahsulot1=input("1-Mahsulot: ")
narx1=float(input("1-mahsulot narxi: "))
soni=int(input("nechta olmoqchisiz? "))

#print(f"1-mahsulot, {mahsulot1}, 1-narx, {narx1}, soni, {soni}")
narx=narx1*soni
print(narx)

mahsulot2=input("2-Mahsulot: ")
narx2=float(input("2-mahsulot narxi: "))
son=int(input("nechta olmoqchisiz? "))

#print(f"2-mahsulot, {mahsulot2}, 2-narx, {narx2}, soni, {soni}")
narxi=narx2*son
print(narxi)

print("Jammi summa: ")
Jami=narx+narxi
print(Jami)

print("Chegirma bilan jammi summa: ")
chegirma=0.9*Jami
print(chegirma)

pul=float(input("Pulni bering: "))

print("qaytim")
qaytim=pul-chegirma
print(qaytim)


print("---- CHEK ----")
print(f"{mahsulot1} x {soni}")
print(f"{mahsulot2} x {soni}")
print(f"Jami: {Jami}")
print(f"Qaytim: {qaytim}")

print("Sana: 11.12.2026 ")
print("Dukoninimiz nomi 'OSIYO' sizni va yaqinlaringizni dukonimizda kutub qolamiz :)")
#print(f"non, {mahsulot1}x{soni}, suv,{mahsulot2}x{son}, Jami:, {Jami}, Qaytim, {qaytim}")