class ThiSinh:
    def __init__(self, ht, ns, d1, d2, d3):
        self.ht = ht
        self.ns = ns
        self.td = d1 + d2 + d3

ht = input()
ns = input()
d1 = float(input())
d2 = float(input())
d3 = float(input())

ts = ThiSinh(ht, ns, d1, d2, d3)

print(ts.ht + ' ' + ts.ns + ' ' + "{:.1f}".format(ts.td))