ton_to_kg = lambda t: t * 1000
kg_to_g = lambda kg: kg * 1000
g_to_mg = lambda g: g * 1000
kg_to_lbs = lambda kg: kg * 2.20462

tons = float(input("Enter weight in tons: "))

kg = ton_to_kg(tons)
g = kg_to_g(kg)
mg = g_to_mg(g)
lbs = kg_to_lbs(kg)

print("Kilograms:", kg)
print("Grams:", g)
print("Milligrams:", mg)
print("Pounds:", lbs)