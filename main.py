def birlashtir(lugat1, lugat2):
    birlashtirilgan_lugat = {}
    for kalit in set(list(lugat1.keys()) + list(lugat2.keys())):
        birlashtirilgan_lugat[kalit] = lugat1.get(kalit, 0) + lugat2.get(kalit, 0)
    return birlashtirilgan_lugat

lugat1 = {'a': 1, 'b': 2, 'c': 3}
lugat2 = {'b': 4, 'c': 5, 'd': 6}

print(birlashtir(lugat1, lugat2))  # {'a': 1, 'b': 6, 'c': 8, 'd': 6}
