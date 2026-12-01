def bryly()->None:
    while True:
        print("a -- pp bryl")
        print("b -- obj bryl")
        print("e -- wyjdz ")
        inp = input().lower().strip()
        if inp == "a":
            jakie_pc_bryl()
        elif inp == "b":
            jakie_obj_bryl()
        elif inp == "z":
            print("wychodze")
            break
        else:
            print("nie ma takiej komendy")







def jakie_pc_bryl()->None:
    while True:
        legenda_pc_bryl()
        inp = input().lower().strip()
        if inp == "z":
            print("wychodze")
            break
        elif inp == "a":
            pc_szescianu()
        elif inp == "b": 
            pc_prostopadloscianu()
        elif inp == "c":
            pc_graniastoslupa()
        elif inp == "d": 
            pc_ostroslupa()
        elif inp == "e":
            pc_walca()
        elif inp == "f": 
            pc_stozka()
        elif inp == "g": 
            pc_kuli()
        else:
            print("nie ma takiej opcji")


def legenda_pc_bryl()->None:
    print("a -- pc_szescianu")
    print("b -- pc_prostopadloscianu")
    print("c -- pc_graniastoslupa")
    print("d -- pc_ostroslupa")
    print("e -- pc_walca")
    print("f -- pc_stozka")
    print("g -- pc_kuli")
    print("z -- wyjdz")




def pc_szescianu() -> None:
    a = float(input("a = ...."))
    print(f"{6 * a ** 2}")



def pc_prostopadloscianu() -> None:
    a = float(input("a = ...."))
    b = float(input("b = ...."))
    c = float(input("c = ...."))
    print(f"{2 * a * b + 2 * a * c + 2 * b * c}")




def pc_graniastoslupa() -> None:
    pp = float(input("Pp = ...."))
    pb = float(input("Pb = ...."))
    print(f"{2 * pp + pb}")




def pc_ostroslupa() -> None:
    pp = float(input("Pp = ...."))
    pb = float(input("Pb = ...."))
    print(f"{pp + pb}")



import math

def pc_walca() -> None:
    r = float(input("r = ...."))
    h = float(input("h = ...."))
    print(f"{2 * math.pi * r * (r + h)}")




def pc_stozka() -> None:
    r = float(input("r = ...."))
    l = float(input("l = ...."))
    print(f"{math.pi * r * (r + l)}")



def pc_kuli() -> None:
    r = float(input("r = ...."))
    print(f"{4 * math.pi * r ** 2}")







# -----------------------------------------------------------------------------------------

                                # obj bryl






def jakie_obj_bryl()->None:
    while True:
        legenda_pc_bryl()
        inp = input().lower().strip()
        if inp == "z":
            print("wychodze")
            break
        elif inp == "a":
            obj_szescianu()
        elif inp == "b": 
            obj_prostopadloscianu()
        elif inp == "c":
            obj_graniastoslupa()
        elif inp == "d": 
            obj_ostroslupa()
        elif inp == "e":
            obj_walca()
        elif inp == "f": 
            obj_stozka()
        elif inp == "g": 
            obj_kuli()
        else:
            print("nie ma takiej opcji")


def legenda_pc_bryl()->None:
    print("a -- obj_szescianu")
    print("b -- obj_prostopadloscianu")
    print("c -- obj_graniastoslupa")
    print("d -- obj_ostroslupa")
    print("e -- obj_walca")
    print("f -- obj_stozka")
    print("g -- obj_kuli")
    print("z -- wyjdz")



def obj_szescianu() -> None:
    a = float(input("a = ...."))
    print(f"{a ** 3}")





def obj_prostopadloscianu() -> None:
    a = float(input("a = ...."))
    b = float(input("b = ...."))
    c = float(input("c = ...."))
    print(f"{a * b * c}")




def obj_graniastoslupa() -> None:
    pp = float(input("Pp = ...."))
    h = float(input("H = ...."))
    print(f"{pp * h}")



def obj_ostroslupa() -> None:
    pp = float(input("Pp = ...."))
    h = float(input("H = ...."))
    print(f"{(1 / 3) * pp * h}")





def obj_walca() -> None:
    r = float(input("r = ...."))
    h = float(input("h = ...."))
    print(f"{math.pi * r ** 2 * h}")





def obj_stozka() -> None:
    r = float(input("r = ...."))
    h = float(input("h = ...."))
    print(f"{(1 / 3) * math.pi * r ** 2 * h}")






def obj_kuli() -> None:
    r = float(input("r = ...."))
    print(f"{(4 / 3) * math.pi * r ** 3}")














