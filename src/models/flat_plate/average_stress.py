
def compute_Ko(discrete_load, axial_stress, plate_width, plate_thickness):
    return discrete_load / (plate_width * plate_thickness) + axial_stress
