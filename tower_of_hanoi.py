def TOH(n, fromRod, toRod, auxRod):
    if n == 0:
        return
    TOH(n - 1, fromRod, auxRod, toRod)
    print("Move disk", n, "from rod", fromRod, "to rod", toRod)
    TOH(n-1, auxRod, toRod, fromRod)

print(TOH(4, 'A', 'C', 'B'))

