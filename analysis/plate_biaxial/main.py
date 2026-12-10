import numpy as np
from pathlib import Path

from clt import Lamina, Layer, TraditionLaminateFactory

from src.models.flat_plate.model import FlatPlateModel
from src.models.flat_plate.geometry import FlatPlateGeometry
from src.models.flat_plate.load import FlatPlateLoad, FlatPlateLoadConfiguration
from src.plotters import PlotTicks, plot_discrete_loaded_part


def perform_analysis():

    # Define geometry
    length = 508e-3
    width = 152.0e-3

    # Define load
    discrete_load = 4445
    long_stress, tran_stress = 25e6, 50e6
    load = FlatPlateLoad(discrete_load, long_stress, tran_stress)

    # Define load configuration
    number_of_loading_points = 1
    load_introduction_width  = 17.8e-3
    load_configuration = FlatPlateLoadConfiguration(load_introduction_width, number_of_loading_points)

    geometry = FlatPlateGeometry(width, length, load_configuration)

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

    model = FlatPlateModel(geometry, load, load_configuration, laminate)
    transverse_slice_location = 5e-3
    path = Path(__file__).parent / "figures"

    normalised_ticks = PlotTicks(
        np.arange(0, 8.1, 1),
        np.arange(0, 8.1, 1),
        np.arange(0, 8.1, 1),
        np.arange(0, 4.1, 0.5),
        np.arange(-2, 2.1, 0.5)
    )
    stress_ticks = PlotTicks(
        np.arange(0, 500.1, 100.0),
        np.arange(0, 500.1, 100.0),
        np.arange(0, 500.1, 100.0),
        np.arange(0.0, 300.1, 50.0),
        np.arange(-150.0, 150.1, 50.0),
    )

    plot_discrete_loaded_part(model, transverse_slice_location, path, stress_ticks, normalise_stress=False)


def main():
    pass


if __name__ == "__main__":
    main()


# End
    