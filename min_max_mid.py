def m(*args):
    mi=min(args)
    ma=max(args)
    sr=sum(args)/len(args)
    mid=args[0]
    for i in args:
        if abs(i-sr)<abs(mid-sr):
            mid=i
    return mi,ma,mid
#просим ввести числа
print("введите числа через пробел")
a=input()
#делим список по пробелам на числа
b=a.split()
#создаем список и добавляем туда числа
lis=[]
for i in b:
    lis.append(float(i))
#вызываем функцию и выводим результат
res=m(*lis)
print(res)