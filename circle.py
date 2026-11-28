import math
#создаем функцию которая считает площадь и длину
def cir(a):
    #проверка на отрицательное
    if a>0:
        sq=round(math.pi*a*a,2)
        l=round(2*math.pi*a,2)
        return sq,l
    else:
        print("число меньше нуля")
#просим ввести радиус
print("введите радиус")
r=float(input())
#выводим результат,где первое число-площадь,второе-длина окружности
sqr=cir(r)
print(sqr)