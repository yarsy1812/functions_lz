#создаем функцию
def secu(hour,min,sec):
    #проверка на отрицательное
    if hour<0 or  min<0 or sec<0:
        print("число меньше нуля")
    else:
        return hour*3600+min*60+sec
#просим ввести данные
print("введите количество часов")
h=int(input())
print("введите количество часов")
m=int(input())
print("введите количество часов")
s=int(input())
res=secu(h,m,s,)
#выводим результат
print(res,"секунд")