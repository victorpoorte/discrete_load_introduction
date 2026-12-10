import numpy as np

from src.plotters import PlotTicks, plot_discrete_loaded_part
from clt import Lamina, Layer, TraditionLaminateFactory

from src.models.cylinder.coupled.model import CoupledCylinderModel
from src.models.cylinder.geometry import CylinderGeometry
from src.models.cylinder.loading import CylinderLoad, CylinderLoadConfiguration

from pathlib import Path


def perform_analysis(config: dict):

    # Define radius (This configuration leads to 5 loading points)
    radius = config["geometry"]["radius"]
    length = config["geometry"]["length"]
    width = config["geometry"]["width"]
    load_introduction_width = config["load_configuration"]["load_introduction_width"]

    # Define load
    discrete_load = config["load"]["discrete"]
    pressure = config["load"].get("pressure", 0)
    cylinder_load = CylinderLoad(discrete_load, pressure)


    # Convert "plate" to cylinder
    load_section_angle = width / radius
    number_of_loading_points = int(round(2 * np.pi / load_section_angle))
    print(number_of_loading_points)
    load_introduction_angle = load_introduction_width / radius

    # Define load configuration
    cylinder_load_config = CylinderLoadConfiguration(load_introduction_angle, number_of_loading_points)

    # Define geometry
    cylinder_geometry = CylinderGeometry(radius, length, cylinder_load_config)

    x_loc = config["data_extraction"]["transverse_extraction_location"]
    x_loc = 0

    orientations = config["laminate"]["orientations"]
    orientations = [0, 45, 0]
    lamina_thickness = config["laminate"]["ply_thickness"]
    lamina = Lamina(**config["material"])
    layers =[Layer(lamina, lamina_thickness, orientation, degrees=True) for orientation in orientations]
    laminate = TraditionLaminateFactory().create_laminate(layers)

    model = CoupledCylinderModel(cylinder_geometry, cylinder_load, cylinder_load_config, laminate)

    model.print_solution_count()

    path = Path(__file__).parent / "figures"

    ticks = PlotTicks(
        np.arange(0, 8.1, 1),
        np.arange(-20, 120.1, 20),
        np.arange(-2, 8.1, 2),
        np.arange(-20, 60.1, 20.0),
        np.arange(-4, 4.1, 1.0)
    )

    plot_discrete_loaded_part(model, x_loc, path, ticks)
    


def main():
    pass


if __name__ == "__main__":
    main()


# End
    