s = input()
letters = "АВЕКМНОРСТУХ"
digits = "0123456789"
if len(s) == 9 or len(s) == 10:
    if s[0] in letters and s[1] in digits and s[2] in digits and s[3] in digits and s[4] in letters and s[5] in letters and s[6] == "_" and s[7] in digits and s[8] in digits and (len(s) == 9 or s[9] in digits):
        print("YES")
    else:
        print("NO")
else:
    print("NO")

