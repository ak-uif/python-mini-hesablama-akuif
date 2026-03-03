#istiafediceden aldiqlarimiz

#ve bezi mentiqi xetalarin duzeldilmesi

name=input("Adınızı daxil edin:")
age=int(input("yaşınızı daxil edin:"))
if age<0 or age>120:
    print("yaşınızı düzgün daxil edin!!!")
weight=float(input("çekinzi daxil edin: "))
if weight<0:
    print("cekinizi düzgün daxil edin!")
elif weight>150:
    print("ariqlayin:)")  
height=float(input("boyunuzu daxil edin:"))
if height<0:
    print("boyunuzu duzgun daxil edin!")
workedhours=float(input("işlədiyiniz saatıda daxil edin:"))
if workedhours<0:
    print("duzgun eded daxil edin!")
hourlysalary=float(input("saatlıq maaşınızı daxil edin:"))


#adı
print(f"adınız:{name}")

#yaşı
currentyear=2026
birthyear=currentyear-age
print(f"doğulduğunuz il {birthyear}")

#BMI
bmi=weight/(height**2)

if bmi < 18.5:
    status = "Çəki azlığı"
elif 18.5 <= bmi < 24.9:
    status = "Normal çəki"
elif 25 <= bmi < 29.9:
    status = "Artıq çəki"
else:
    status = "Obezlik (Piylənmə)"

print(f"BMI NƏticəniz: {bmi} yəni: {status}")


#maas
totalmoney=workedhours*hourlysalary
print(f"Maaşınız:{totalmoney}")
if totalmoney > 2000:
    print("Təbriklər yaxşı qazancınız var! ")



