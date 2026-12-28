duration = int(input("duratoin in seconds:"))
H = duration // 3600
M = (duration%3600)//60
S = (duration%3600)%60
print (f"{H} h {M} m {S} s")