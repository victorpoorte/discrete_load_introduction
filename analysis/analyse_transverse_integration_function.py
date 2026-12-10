import numpy as np


from plotting import Line, SingleFigure
from clt import Lamina, Layer, TraditionLaminateFactory

from src.models.flat_plate.model import FlatPlateModel
from src.models.flat_plate.geometry import FlatPlateGeometry
from src.models.flat_plate.load import FlatPlateLoad
from src.models.flat_plate.multi_loaded.load_configuration import LoadConfiguration

Pa2MPa = 1e-6

def perform_analysis():

    # Material properties
    E1 = 73.1e9
    E2 = E1
    G12 = 5.17e9
    v12 = 0.05
    lamina_thickness = 0.1905e-3
    lamina = Lamina(E1, E2, v12, G12)
    orientations = [45, 0, 45]
    layers =[Layer(lamina, lamina_thickness, orientation, degrees=True) for orientation in orientations]
    laminate = TraditionLaminateFactory().create_laminate(layers)

    # Define load
    discrete_load = 4e3
    long_stress, tran_stress = 0, 0
    load = FlatPlateLoad(discrete_load, long_stress, tran_stress)

    # Define load configuration
    number_of_loading_points = 2
    load_introduction_width  = 0.01
    load_spacing = 0.02
    factor = 5
    long_lines = list()
    slice_lines = list()
    for factor in [3, 5, 7, 9]:
        left_first_load_offset = (2 * load_introduction_width + load_spacing) * factor
        load_configuration = LoadConfiguration(load_introduction_width, number_of_loading_points, left_first_load_offset, load_spacing)


        # Define geometry
        length = 2.0
        width = 2 * (load_introduction_width + left_first_load_offset) + load_spacing
        geometry = FlatPlateGeometry(width, length, load_configuration)

        # Define extraction location
        x_loc = 0.01

        # Define the discrete loading model
        number_of_summation_terms = 1000
        model = FlatPlateModel(geometry, load, load_configuration, laminate, number_summation_terms=number_of_summation_terms)

        # Define sampling locations
        ys = np.linspace(0, geometry.width, int(1e3))
        xs = np.linspace(0, geometry.length, int(1e3))

        # Plot decay of transverse stress
        stresses = model.stress_transverse(xs, geometry.width / 2) * Pa2MPa
        long_lines.append(Line(xs, stresses.flatten(), factor))

        # Plot transverse stress along loading edge
        stresses = model.stress_transverse(x_loc, ys) * Pa2MPa
        slice_lines.append(Line(ys, stresses.flatten(), factor))

    x_ticks = list(np.linspace(0, 1, num=5))
    y_ticks = list(np.linspace(-20, 120, num=8))
    fig = SingleFigure(long_lines, "Longitudinal Coordinate [m]", "Transverse Stress [MPa]", x_ticks=x_ticks, y_ticks=y_ticks)
    fig = SingleFigure(slice_lines, "Transverse Coordinate [m]", "Transverse Stress [MPa]", x_ticks=x_ticks, y_ticks=y_ticks)

    fig.show()
 

def main():
    pass


if __name__ == "__main__":
    main()


# End
    