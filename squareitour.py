s =int(input("Enter the start range : "))
e =int(input("Enter the end range : "))

ev_sq =[]
od_sq =[]

for n in range(s,e+1):
    sq = n **2
    if sq % 2== 0:
        ev_sq.append(sq)
    else:
        od_sq.append(sq)
        
        

print(f"\neven squares between {s} and {e}: {ev_sq}")
print(f"odd squares between {s} and {e}: {od_sq}")