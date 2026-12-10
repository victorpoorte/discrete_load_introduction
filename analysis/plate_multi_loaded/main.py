from pathlib import Path
import numpy as np

from src.plotters import PlotTicks, plot_discrete_loaded_part
from clt import Lamina, Layer, TraditionLaminateFactory

from src.models.flat_plate.model import FlatPlateModel
from src.models.flat_plate.geometry import FlatPlateGeometry
from src.models.flat_plate.load import FlatPlateLoad
from src.models.flat_plate.multi_loaded.load_configuration import LoadConfiguration


def perform_analysis():

    # Define geometry
    length = 508e-3
    width = 152.0e-3

    # Define load
    discrete_load = 4445
    long_stress, tran_stress = 0, 0
    load = FlatPlateLoad(discrete_load, long_stress, tran_stress)

    # Define load configuration
    number_of_loading_points = 2
    load_introduction_width  = 17.8e-3
    load_spacing = load_introduction_width * 2
    left_first_load_offset = width / 2 - load_spacing / 2 - load_introduction_width
    load_configuration = LoadConfiguration(load_introduction_width, number_of_loading_points, left_first_load_offset, load_spacing)

    geometry = FlatPlateGeometry(width, length, load_configuration)

    # Material properties
    lamina_props = {
        "E1": 73.1e9,
        "E2": 73.1e9,
        "G12": 5.17e9,
        "v12": 0.05
    }
    lamina_thickness = 0.1905e-3
    lamina = Lamina(**lamina_props)
    orientations = [45, 0, 45]
    layers =[Layer(lamina, lamina_thickness, orientation, degrees=True) for orientation in orientations]
    laminate = TraditionLaminateFactory().create_laminate(layers)

    model = FlatPlateModel(geometry, load, load_configuration, laminate)

    transverse_slice_location = 5e-3

    path = Path(__file__).parent / "figures"

    # plot_ticks = PlotTicks(
    #     np.arange(-0.25, 1.51, 0.25),
    #     np.arange(-0.4, 1.1, 0.2),
    #     np.arange(-1, 5.1, 1.0),
    #     np.arange(-1, 2.1, 0.5),
    #     np.arange(-1.5, 1.51, 0.5),
    # )
    # plot_ticks = None
    stress_ticks = PlotTicks(
        np.arange(0, 100.1, 20.0),
        np.arange(-20, 60.1, 10.0),
        np.arange(0, 300.1, 50.0),
        np.arange(0.0, 150.1, 25.0),
        np.arange(-150.0, 150.1, 50.0),
    )
    plot_discrete_loaded_part(model, transverse_slice_location, path, stress_ticks, normalise_stress=False)
 
# End
    