from pathlib import Path

from src.plotters import plot_discrete_loaded_part
from clt import Lamina, Layer, TraditionLaminateFactory

from src.models.flat_plate.model import FlatPlateModel
from src.models.flat_plate.geometry import FlatPlateGeometry
from src.models.flat_plate.load import FlatPlateLoad, FlatPlateLoadConfiguration


def perform_analysis():

    # Define geometry
    length = 508e-3
    width = 152.0e-3

    # Define load
    discrete_load = 4445
    long_stress, tran_stress = 0, 0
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

    transverse_slice_location = 5e-3

    model = FlatPlateModel(geometry, load, load_configuration, laminate)
    path = Path(__file__).parent / "figures"

    plot_discrete_loaded_part(model, transverse_slice_location, path)

 

def main():
    pass


if __name__ == "__main__":
    main()


# End
    