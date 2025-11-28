#sonlar ustida amallar
#x = int(input('sonni kiriting:\n>>>'))
#print("sonni kvadrati ", x**2, " GA teng")

#a = float(input("birinchi sonni kiriting:\n>>>"))
#b = float(input("ikkinchi sonni kiriting:\n>>>"))
#print(f"{a}+{b}=", a+b)
#print(f"{a}+{b}=", a-b)
#print(f"{a}*{b}=", a*b)

#sinlar ustida amallar 1daraja sonlarni qoshish
#a = int(input("birinchi sonni kiriting:\n>>>"))
#b = int(input("ikkinchi sonni kiriting:\n>>>"))
#c = a + b
#print(c)
  
        # sonlar ustida amallar 2daraja
#a = int(input("birinchi sonni kiriting:\n>>>"))
#b = int(input("ikkinchi sonni kiriting:\n>>>"))
#c = int(input("uchinchi sonni kiriting:\n>>>"))
#d = a + b + c / 3
#print(d)  

          #sonlar ustida amallar 3 daraja foydalanuvchidan son olib uni juft yoki tow ekanligini aniqlash
#n = int(input("sonni kiriting: "))
#if n % 2 == 0:
         #print('juft')
#else:
         #print('toq')  
         
                #sonlar ustida amallar 4 daraja
#a = float(input("a:"))  
#b = float(input("b:"))   
#c = float(input("c:")) 
#D = b*b - 4*a*c
#if D < 0:
  #  print("ildiz yoq") 
#elif D == 0:
                  #  x = -b / (2*a)
                #    print('yagona ildiz:', x)
#else:
                 #   x1 = (-b + math.sqrt(D)) / (2*a)
                  #  x2 = (-b - math.sqrt(D)) / (2*a)
#print("2 ta ildiz:",x1, "va", x2)

#sonlar ustida amallar 5 daraja faktaeilallarni hisoblash
#n = int(input('sonni kiriting: '))
#fact = 1
#for i in range(1, n+1):
  #  fact *= i
    #print("faktaeila:", fact)
 
# sonlar ustida amallar 6 daraja yigindini 2 Dil usulda topish
#n = int(input("N: "))
#sikl_yigindisi = 0
#loop bilan
#for i in range(1, n+1):
  #  sikl_yigindisi += i
#formula yigindisi
#formula_yigindisi = n * (n + 1) // 2
#print("Sikl natija: ", sikl_yigindisi)
#print("formula natija: ", formula_yigindisi)

#sonlar ustida amallar 7 daraja tub sonlarni topish
#n = int(input("N:"))
#for num  in range(2, n+1):
  #  tub = True
   # for i in range(2, int(num ** 0.5) + 1):
      #  if num % i == 0:
         #   tub = False
          #  break
        #if tub:
               # print(num)
          
          #sonlar ustida amallar 8 daraja Fibonacci ketmakerligi
#n = int(input("Nechanchi element?"))
#a, b = 0, 1
#for i in range(n):
  #  a, b = b, a+b
    #print("Natija:", a)
    
    #sonlar ustida amallar 9 daraja royxatdan eng katta va kichik sonlarni topish
#arr = [11, 1, 8, 12, 19, 15, 25, 20]
#max_val = arr[0]
#min_val = arr[0]
#for x in arr:
#    if x > max_val:
  #      max_val = x
  #  if x < min_val:
      #   min_val = x
       #  print("Eng katta:", max_val)
        # print("Eng kichik:",min_val)
        
        #sonlar ustida amallar bubble sort
#arr = [12, 2, 25, 3, 7, 11, 10, 19, 17]
#n = len(arr)
#for i in range(n):
   # for j in range(0, n-i-1):
       # if arr[j] > arr[j +1]:
            #arr[j], arr[j +1] = arr[j +1], arr[j]
            #print("Saralangan tartibi:", arr)
    
    #selection sort
arr = [12, 2, 25, 3, 7, 11, 10, 19, 17]
n = len(arr)
for i in range(n):
    min_idx = i
    for j in range(i + 1, n):
        if arr[j] < arr[min_idx]:
            min_idx = j
    arr[i], arr[min_idx] = arr[min_idx], arr[i]
    print("Saralangan natija:", arr)
      
            
