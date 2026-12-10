"""
These are the settings used to compare the plate and the cylindrical models.

This entails setting the radius to a large number, such that the
cylindrical model resembles a flat plate.
"""

GEOMETRY = {
    "length": 1.0,
    "width": 314.16e-3,
    "radius": 250.0e-3
}

LOAD = {
    "discrete": 10.0e3,
}

LOAD_CONFIGURATION = {
    "load_introduction_width": 50.0e-3,
}

MATERIAL = {
    "name": "Material",
    "E1": 73.1e9,
    "E2": 73.1e9,
    "v12": 0.05,
    "G12": 5.17e9,
    "G13": 5.17e9,
    "G23": 5.17e9,
}

LAMINATE = {
    "ply_thickness": 0.1905e-3,
    "orientations": [45, 0, 45],
}

EXTRACTION = {
    "transverse_extraction_locations": [5.0e-3],


}

# MESH = {
#     "sizes": [0.5, 5],
#     "section_length": 125.0,
#     "transition_length": 125.0,
# }

# MESH_TESTING = {
#     "sizes": [5.0, 25],
#     "section_length": 10.0,
#     "transition_length": 100.0,
# }

# BOUNDARY_SETTINGS = {
#     "revolved_symmetry_BC": True,
#     "rotation_loading_edge_BC": True,
# }