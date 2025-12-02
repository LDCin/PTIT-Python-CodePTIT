t = int(input())

def zodiac_sign(day, month):
    zodiac = {
        "Bach Duong":  ((21, 3),  (19, 4)),
        "Kim Nguu":    ((20, 4),  (20, 5)),
        "Song Tu":     ((21, 5),  (20, 6)),
        "Cu Giai":     ((21, 6),  (22, 7)),
        "Su Tu":       ((23, 7),  (22, 8)),
        "Xu Nu":       ((23, 8),  (22, 9)),
        "Thien Binh":  ((23, 9),  (22, 10)),
        "Thien Yet":   ((23, 10), (22, 11)),
        "Nhan Ma":     ((23, 11), (21, 12)),
        "Ma Ket":      ((22, 12), (19, 1)),
        "Bao Binh":    ((20, 1),  (18, 2)),
        "Song Ngu":    ((19, 2),  (20, 3)),
    }

    for name, ((d1, m1), (d2, m2)) in zodiac.items():
        if (month == m1 and day >= d1) or (month == m2 and day <= d2):
            return name

while t > 0:
    d, m = map(int, input().split())
    print(zodiac_sign(d, m))
    t -= 1