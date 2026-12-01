def plaskie()->None:
    while True:
        print("a -- pp fig plaskich")
        print("b -- obw fig plaskich")
        print("z -- wyjdz ")
        inp = input().lower().strip()
        if inp == "a":
            jakie_pp()
        elif inp == "b":
            jakie_obw()
        elif inp == "z":
            print("wychodze")
            break
        else:
            print("nie ma takiej komendy")







def jakie_pp()->None:
    while True:
        legenda_pp()
        inp = input().lower().strip()
        if inp == "z":
            print("wychodze")
            break
        elif inp == "a":
            pp_kwadratu()
        elif inp == "b": 
            pp_porstokata()
        elif inp == "c":
            pp_rownolegloboku()
        elif inp == "d": 
            pp_trapezu()
        elif inp == "e":
            pp_trojkata()
        elif inp == "f": 
            pp_rombu()
        else:
            print("nie ma takiej opcji")


def legenda_pp()->None:
    print("a -- pp_kwadratu")
    print("b -- pp_porstokata")
    print("c -- pp_rownolegloboku")
    print("d -- pp_trapezu")
    print("e -- pp_trojkonta")
    print("f -- pp_rombu")
    print("z -- Exsit")
    




def pp_kwadratu()->None:
    a = float(input("a = ...."))
    print(f"{a**2}")

def pp_porstokata()->None:
    a = float(input("a = ...."))
    b = float(input("b = ...."))
    print(f"{a*b}")



def pp_rownolegloboku()->None:
    a = float(input("a = ...."))
    b = float(input("b = ...."))
    print(f"{a*b}")


def pp_trapezu() -> None:
    a = float(input("a = ...."))
    b = float(input("b = ...."))
    h = float(input("h = ...."))
    print(f"{((a + b) * h) / 2}")




def pp_trojkata() -> None:
    a = float(input("a = ...."))
    h = float(input("h = ...."))
    print(f"{(a * h) / 2}")


def pp_rombu()->None:
    a = float(input("a = ...."))
    h = float(input("h = ...."))
    print(f"{a*h}")




# -----------------------------------------------------------------------------

                            # obwody figor plaskich


def jakie_obw()->None:
    while True:
        legenda_obw()
        inp = input().lower().strip()
        if inp == "z":
            print("wychodze")
            break
        elif inp == "a":
            obw_kwadratu()
        elif inp == "b": 
            obw_prostokata()
        elif inp == "c":
            obw_rownolegloboku()
        elif inp == "d": 
            obw_trapezu()
        elif inp == "e":
            obw_trojkata()
        elif inp == "f": 
            obw_rombu()
        else:
            print("nie ma takiej opcji")




def legenda_obw()->None:
    print("a -- obw_kwadratu")
    print("b -- obw_porstokata")
    print("c -- obw_rownolegloboku")
    print("d -- obw_trapezu")
    print("e -- obw_trojkonta")
    print("f -- obw_rombu")
    print("z -- Exsit")





def obw_kwadratu()->None:
    a = float(input("a = ...."))
    print(f"{4*a}")

def obw_prostokata() -> None:
    a = float(input("a = ...."))
    b = float(input("b = ...."))
    print(f"{2 * a + 2 * b}")




def obw_rownolegloboku() -> None:
    a = float(input("a = ...."))
    b = float(input("b = ...."))
    print(f"{2 * a + 2 * b}")



def obw_trapezu() -> None:
    a = float(input("a = ...."))
    b = float(input("b = ...."))
    c = float(input("c = ...."))
    d = float(input("d = ...."))
    print(f"{a + b + c + d}")





def obw_trojkata() -> None:
    a = float(input("a = ...."))
    b = float(input("b = ...."))
    c = float(input("c = ...."))
    print(f"{a + b + c}")



def obw_rombu() -> None:
    a = float(input("a = ...."))
    print(f"{4 * a}")























            





