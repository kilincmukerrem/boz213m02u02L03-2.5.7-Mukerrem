metin = input("Bir metin girin: ")


metin2 = metin.replace(' ','')


if len(metin2) > 1 and metin2.upper() == metin2[::-1].upper():
	print("It's a palindrome")
else:
	print(metin)
