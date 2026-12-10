"""
These are the settings used to compare the plate and the cylindrical models.

This entails setting the radius to a large number, such that the
cylindrical model resembles a flat plate.
"""

GEOMETRY = {
    "length": 1.0e3,
    "width": 314.16,
    "radii": [250.0, 500.0, 1.0e3]
}

LOAD = {
    "discrete": 10.0e3,
}

LOAD_CONFIGURATION = {
    "load_introduction_width": 50.0,
}

MATERIAL = {
    "name": "Material",
    "E1": 73.1e3,
    "E2": 73.1e3,
    "v12": 0.05,
    "G12": 5.17e3,
    "G13": 5.17e3,
    "G23": 5.17e3,
}

LAMINATE = {
    "ply_thickness": 0.1905,
    "orientations": [45, 0, 45],
}

EXTRACTION = {
    "transverse_extraction_location": 800.0,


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