

def warunki()->None:
    while True:
        print("a -- warunek budowy trojkata")
        print("z -- wyjdz ")
        inp = input().lower().strip()
        if inp == "a":
            czy_to_tr
        elif inp == "z":
            print("wychodze")
            break
        else:
            print("nie ma takiej komendy")





def czy_to_tr(a:float,b:float,c:float)->None:
    a = float(input("a = "))
    b = float(input("b = "))
    c = float(input("c = "))
    x = [a,b,c]
    x.sort()
    a,b,c = x
    if a + b > c:
        print("Tak to jest tr")
    else:
        print("To nie jest tr")
