from ...flat_plate import stress_functions



def f_x(An_terms, Cn, phis, plate_width, integration_constant, traverse_stress, x):
    y = plate_width / 2
    return stress_functions.stress_y(
        An_terms, Cn, phis, plate_width, integration_constant, traverse_stress, x, y
    )
