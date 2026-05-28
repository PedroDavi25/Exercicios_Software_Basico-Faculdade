# Exercício 15
def quadrado_magico():
    nums = [1,2,3,4,5,6,7,8,9]

    for a in nums:
        for b in nums:
            if b == a: continue
            for c in nums:
                if c in (a, b): continue

                if a + b + c != 15:
                    continue

                for d in nums:
                    if d in (a, b, c): continue
                    for e in nums:
                        if e in (a, b, c, d): continue
                        for f in nums:
                            if f in (a, b, c, d, e): continue

                            if d + e + f != 15:
                                continue

                            for g in nums:
                                if g in (a, b, c, d, e, f): continue
                                for h in nums:
                                    if h in (a, b, c, d, e, f, g): continue
                                    for i in nums:
                                        if i in (a, b, c, d, e, f, g, h): continue

                                        # verifica todas as condições
                                        if (g + h + i == 15 and
                                            a + d + g == 15 and
                                            b + e + h == 15 and
                                            c + f + i == 15 and
                                            a + e + i == 15 and
                                            c + e + g == 15):

                                            print(a, b, c)
                                            print(d, e, f)
                                            print(g, h, i)
                                            print()

quadrado_magico()