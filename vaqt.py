s=int(input("Sekundni kiriting: "))
soat=s//3600
min=(s//3600)//60
sek=(s//3600)%60
print(soat, "soat", min, "Minut", sek,"sekund")