marka = input("Avtomobil markasini kiriting: ")
model = input("Avtomobil modelini kiriting: ")
yil = int(input("Ishlab chiqarilgan yilini kiriting: "))
narx = float(input("Avtomobil narxini kiriting (mln so'mda): "))

avto = (
    f"Avtomobilimiz sotiladi. "
    f"Markasi: {marka}. "
    f"Modeli: {model}. "
    f"Ishlab chiqarilgan yili: {yil}. "
    f"Narxi: {narx} mln so'm."
)

print(avto)