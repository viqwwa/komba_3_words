from math import *

def perms(word, x, c, i1, i2, i3, i4):
    choose_positions = 1
    length = 8

    #считаем количество способов выбрать позиции в слове
    for idx in [i1, i2, i3, i4]:
        if x[idx] > 0:
            choose_positions *= comb(length, x[idx])
            length -= x[idx]
    word *= choose_positions

    #считаем количество способов поставить буквы на эти позиции
    for idx in [i1, i2, i3, i4]:
        total = 0
        for i in range(c[idx] + 1):
            total += (-1)**i * comb(c[idx], i) * (c[idx] - i) ** x[idx]
        word *= total
    return word


result = 0
#представляем позиции слов как множества
for s1_3 in range(4, 8):
    for x1 in range(0, 3):
        x2 = s1_3 - x1
        x3 = 3 - x1
        x4 = 2 - x1
        x5 = 8 - x1 - x2 - x3
        x6 = 8 - x1 - x3 - x4
        x7 = 8 - x1 - x2 - x4

        if x3 >= 0 and x5 >= 0 and x6 >= 0 and x7 >= 0:
            solutions = [x1, x2, x3, x4, x5, x6, x7]
            count_not_empty = 0
            for x in solutions:
                if x > 0: count_not_empty += 1

            #распределяем количество уникальных букв по группам x1, x2, ..., x7
            for c1 in range(x1 + 1):
                if c1 == 0 and x1 != 0: continue
                for c2 in range(x2 + 1):
                    if c2 == 0 and x2 != 0: continue
                    for c3 in range(x3 + 1):
                        if c3 == 0 and x3 != 0: continue
                        for c4 in range(x4 + 1):
                            if c4 == 0 and x4 != 0: continue
                            for c5 in range(x5 + 1):
                                if c5 == 0 and x5 != 0: continue
                                for c6 in range(x6 + 1):
                                    if c6 == 0 and x6 != 0: continue
                                    for c7 in range(x7 + 1):
                                        counts_unique = [c1, c2, c3, c4, c5, c6, c7]
                                        if c7 == 0 and x7 != 0 or sum(counts_unique) > 10: continue
                                        alphabet = 10
                                        choose_leters = 1
                                        
                                        #считаем количество способов выбрать буквы
                                        for c in counts_unique:
                                            if c > 0: 
                                                choose_leters *= comb(alphabet, c)
                                                alphabet -= c
                                
                                        word1, word2, word3 = 1, 1, 1
                                        word1 = perms(word1, solutions, counts_unique, 0, 1, 2, 4)
                                        word2 = perms(word2, solutions, counts_unique, 0, 2, 3, 5)
                                        word3 = perms(word3, solutions, counts_unique, 0, 1, 3, 6)

                                        result += choose_leters * word1 * word2 * word3

print(result)