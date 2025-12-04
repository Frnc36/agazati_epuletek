def feladat1():
    print("I/A:\n")
    jatekosnev = input("\tJátékosnév: ")
    szerepkor = input("\tszerepkör: ")

    print("I/B:\n")
    hp = ""
    if szerepkor == "varázsló":
        hp = "2"
    elif szerepkor == "harcos":
        hp = "10"
    else:
        hp = "8"
    print(f"\tÜdvözlünk {jatekosnev}, {hp} életed van!")