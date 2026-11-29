def pal(a):
    a=a.lower()
    spis=a.replace(" ","")
    spis=list(spis)
    spis1=[]
    for i in spis:
        spis1.insert(0,i)
    if spis == spis1:
        print("Это палиндром")
    else:
        print("Это не палиндром")
print("введите слово или фразу")
a1=input()
pal(a1)

