import numpy as np


from plotting import Line, SingleFigure
from clt import Lamina, Layer, TraditionLaminateFactory

from src.models.flat_plate.model import FlatPlateModel
from src.models.flat_plate.geometry import FlatPlateGeometry
from src.models.flat_plate.load import FlatPlateLoad
from src.models.flat_plate.multi_loaded.load_configuration import LoadConfiguration


def analyse_summation_terms():

    # Define load
    discrete_load = 10e3
    long_stress, tran_stress = 0, 0
    load = FlatPlateLoad(discrete_load, long_stress, tran_stress)

    # Define load configuration
    number_of_loading_points = 2
    load_introduction_width  = 0.01
    load_spacing = 0.1
    loading_section = load_spacing + 2 * load_introduction_width
    left_edge_factor = 10
    left_first_load_offset = loading_section * left_edge_factor
    load_configuration = LoadConfiguration(load_introduction_width, number_of_loading_points, left_first_load_offset, load_spacing)


    # Define geometry
    length = 1.0
    # width = 0.5
    width = loading_section + 2 * left_first_load_offset
    geometry = FlatPlateGeometry(width, length)

    # Define extraction location
    x_loc = 5e-3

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

    number_of_summation_terms = 180


    lines = list()
    for number_of_summation_terms in [270, 360, 450, 540]:
        model = FlatPlateModel(geometry, laminate, load, load_configuration, number_summation_terms=number_of_summation_terms)

        # Define sampling locations
        ys = np.linspace(0, geometry.width, int(1e3))

        # Plot transverse stress along loading edge
        stresses = model.stress_transverse(x_loc, ys)
        line = Line(ys, stresses.flatten(), number_of_summation_terms)
        lines.append(line)
    fig = SingleFigure(lines, "Transverse Coordinate [m]", "Transverse Stress [Pa]")
    fig.show() 


def analyse_left_edge_factor():

    # Define load
    discrete_load = 10e3
    long_stress, tran_stress = 0, 0
    load = FlatPlateLoad(discrete_load, long_stress, tran_stress)

    # Define load configuration
    number_of_loading_points = 2
    load_introduction_width  = 0.01
    load_spacing = 0.1
    loading_section = load_spacing + 2 * load_introduction_width

    lines = list()
    for left_edge_factor in [0.5, 3, 4, 5]:
        left_first_load_offset = loading_section * left_edge_factor
        load_configuration = LoadConfiguration(load_introduction_width, number_of_loading_points, left_first_load_offset, load_spacing)


        # Define geometry
        length = 1.0
        # width = 0.5
        width = loading_section + 2 * left_first_load_offset
        geometry = FlatPlateGeometry(width, length)

        # Define extraction location
        x_loc = 5e-3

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

        number_of_summation_terms = 500

        model = FlatPlateModel(geometry, laminate, load, load_configuration, number_summation_terms=number_of_summation_terms)

        # Define sampling locations
        ys = np.linspace(0, geometry.width, int(1e3))

        # Plot transverse stress along loading edge
        stresses = model.stress_transverse(x_loc, ys).flatten().real

        mask = ys <= left_first_load_offset / 4
        stresses_in_buffer = stresses[mask]
        print(sum(stresses_in_buffer) / max(stresses), max(abs(stresses_in_buffer)), max(abs(stresses_in_buffer)) / max(abs(stresses)))
        line = Line(ys, stresses.flatten(), left_edge_factor)
        lines.append(line)
    fig = SingleFigure(lines, "Transverse Coordinate [m]", "Transverse Stress [Pa]")
    fig.show() 

def perform_analysis():
    analyse_left_edge_factor()

def main():
    pass


if __name__ == "__main__":
    main()


# End
    