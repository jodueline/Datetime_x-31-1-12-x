#DIAS
A1=0   #VALORES PERMITIDOS 0-3
A2=0   #VALORES PERMITIDOS 0-9

#MESES

B1=0   #VALORES PERMITIDOS 0-1 
B2=1  #CALORES PERMITIDOS 0-9

#AÑOS
c1_4=0
n3=0

# un año tiene 374 dias para este programa 
 

c1_4 =int(input("introduce el año del que quieras hacer la lista: "))
mes=int(input("que mes quieres recorrer 0-12: "))
nnn=(mes*31)+1

for i in range(nnn):
	A2=A2+1
	if A2<10:
		print(A1 , A2 , B1 , B2 , c1_4 )

	elif A2>9:
		print(A2,B1,B2,c1_4)
		if A2>30:
			A2=0
			B2=B2+1
			if B2>9:
				print(A2,B2,c1_4)
				break
if nnn>281:
	n3=nnn-280
for i in range(n3):
	A2=A2+1
	if A2<10:
		print(A1,A2,B2,c1_4)

	elif A2>9:
		print(A2,B2,c1_4)
		if A2>30:
			A2=0
			B2=B2+1
			if B2>12:
				print("jodue")
				break
# Erick Josue Perez 
# @Yaret_hanns instagram 
# Jodue_line


