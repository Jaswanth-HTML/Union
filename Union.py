set1 = {"A", "B", "C", "D", "E"}
set2 = {"B", "D", "V", "X", "Y", "Z"}

union = set1.union(set2)

total_guests = list(union)

print(f"""The total no. of guests inveted to the party are :- {len(total_guests)}
The Guests are :- {total_guests}""")