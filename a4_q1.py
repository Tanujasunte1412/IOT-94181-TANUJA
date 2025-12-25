# Conversion functions
def km_to_m(km):
    return km * 1000

def m_to_cm(m):
    return m * 100

def cm_to_mm(cm):
    return cm * 10

def feet_to_inches(ft):
    return ft * 12

def inches_to_cm(inch):
    return inch * 2.54

# Distance converter
def distance_converter(distance, conversion_type, func):
    result = func(distance)
    print(f"{distance} ({conversion_type}) = {result}")

# Input
distance = float(input("Enter distance value: "))

distance_converter(distance, "km to m", km_to_m)
distance_converter(distance, "m to cm", m_to_cm)
distance_converter(distance, "cm to mm", cm_to_mm)
distance_converter(distance, "feet to inches", feet_to_inches)
distance_converter(distance, "inches to cm", inches_to_cm)
