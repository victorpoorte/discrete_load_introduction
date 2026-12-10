import numpy as np
from pathlib import Path
from src.plotters import PlotTicks, StressPlotter, plot_discrete_loaded_part
from plotting import Line, SingleFigure
from clt import Lamina, Layer, TraditionLaminateFactory


from src.models.cylinder.geometry import CylinderGeometry
from src.models.cylinder.uncoupled.model import UncoupledCylinderModel
from src.models.cylinder.loading import CylinderLoad, CylinderLoadConfiguration
from src.models.cylinder.uncoupled.transverse_boundary_resolvers.multi_loaded_plate_resolver import TransverseBoundaryResolver


def perform_analysis():

    # Define geometry
    # length = 2.0
    # radius = 0.5
    # number_of_loading_points = 3
    # load_introduction_angle  = np.pi / 20
    # discrete_load = 4e3

    length = 1.0
    radius = 0.25
    number_of_loading_points = 5
    load_introduction_width = 0.05
    load_introduction_angle  = load_introduction_width / radius
    discrete_load = 10e3

    # Define load
    pressure = 0
    load = CylinderLoad(discrete_load, pressure)

    # Define load configuratio4
    load_configuration = CylinderLoadConfiguration(load_introduction_angle, number_of_loading_points)

    geometry = CylinderGeometry(radius, length, load_configuration)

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

    # Define boundary condition resolver
    boundary_resolver = TransverseBoundaryResolver(
        geometry, laminate, load, load_configuration
    )

    model = UncoupledCylinderModel(geometry, load, load_configuration, laminate, boundary_condition_resolver=boundary_resolver)


    transverse_slice_location = 5e-3
    dir_path = Path(__file__).parent / "figures"
    # plot_ticks = PlotTicks(
    #     np.arange(0.0, 14.1, 2.0),
    #     np.arange(0.0, 14.1, 2.0),
    #     np.arange(-2.0, 18.1, 2.0),
    #     np.arange(-2.0, 18.1, 2.0),
    #     np.arange(-3.0, 3.1, 1.0),
    # )
    ticks = PlotTicks(
        np.arange(0, 8.1, 1),
        np.arange(-20, 120.1, 20),
        np.arange(-2, 8.1, 2),
        np.arange(-20, 60.1, 20.0),
        np.arange(-4, 4.1, 1.0)
    )
    plot_discrete_loaded_part(model, transverse_slice_location, dir_path, ticks)
 

def main():
    pass


if __name__ == "__main__":
    main()


# End
    