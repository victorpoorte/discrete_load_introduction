import numpy as np
import pandas as pd

from src.fe_data_loader import FEDataLoader, Sets
from src.plotters import CompareModels
from src.models.cylinder.cylinder_to_plate_conversion import cylinder_to_plate
from clt import Lamina, Layer, TraditionLaminateFactory

from src.models.cylinder.coupled.model import CoupledCylinderModel
from src.models.cylinder.geometry import CylinderGeometry
from src.models.cylinder.uncoupled.model import UncoupledCylinderModel
from src.models.cylinder.loading import CylinderLoad, CylinderLoadConfiguration
from src.models.cylinder.uncoupled.transverse_boundary_resolvers.multi_loaded_plate_resolver import TransverseBoundaryResolver

from src.models.flat_plate.model import FlatPlateModel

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
    load_introduction_angle = load_introduction_width / radius
    # cylinder_load.discrete *= number_of_loading_points

    # Define load configuration
    cylinder_load_config = CylinderLoadConfiguration(load_introduction_angle, number_of_loading_points)

    # Define geometry
    cylinder_geometry = CylinderGeometry(radius, length, cylinder_load_config)

    x_loc = config["data_extraction"]["transverse_extraction_location"]

    orientations = config["laminate"]["orientations"]
    lamina_thickness = config["laminate"]["ply_thickness"]
    lamina = Lamina(**config["material"])
    layers =[Layer(lamina, lamina_thickness, orientation, degrees=True) for orientation in orientations]
    laminate = TraditionLaminateFactory().create_laminate(layers)

    plate_args = cylinder_to_plate(cylinder_geometry, cylinder_load, cylinder_load_config, laminate)

    # Define boundary condition resolver
    boundary_resolver = TransverseBoundaryResolver(
        cylinder_geometry, laminate, cylinder_load, cylinder_load_config
    )

    cylinder_model = UncoupledCylinderModel(cylinder_geometry, cylinder_load, cylinder_load_config, laminate, boundary_condition_resolver=boundary_resolver, number_summation_terms=300)
    coupled_cylinder_model = CoupledCylinderModel(cylinder_geometry, cylinder_load, cylinder_load_config, laminate, number_summation_terms=180)
    coupled_cylinder_model.print_solution_count()
    plate_model = FlatPlateModel(*plate_args, laminate, number_summation_terms=300)


    # coupled_cylinder_model.print_solution_count()

    # models = [cylinder_model, coupled_cylinder_model, plate_model]
    # models = [plate_model]
    models = [cylinder_model, coupled_cylinder_model]


    # Define if the plotted stresses are to be normalised
    normalise_stresses = False
    normalise_coordinates = True

    x_mult = 1 if normalise_coordinates else length

    Pa2MPa = 1e-6
    compare_models = CompareModels(models, normalise_stress=normalise_stresses, stress_factor=Pa2MPa)

    # Create plots
    decay_long = compare_models.plot_longitudinal_decay()
    decay_tran = compare_models.plot_transverse_decay()
    slice_tran = compare_models.plot_transverse_slice(x_loc)
    slice_long = compare_models.plot_longitudinal_slice(x_loc)
    slice_shear = compare_models.plot_shear_slice(x_loc)


    # Define FE path and load data
    m2mm = 1e3
    rotational_symmetry = "true"
    file_name = f"cylinder_R{int(radius*m2mm)}_symmetry_{rotational_symmetry}"
    label = "Finite-Element"

    path_to_file = Path("results", file_name, f"results_{file_name}.csv")
    fe_data_handler = FEDataLoader(path_to_file)


    # Define line variables and extract

    factor = 1 / (laminate.thickness * m2mm) / number_of_loading_points
    if normalise_stresses:
        factor /= plate_model.far_field_longitudinal


    normalised_ticks = np.arange(0, 1.01, 0.2)
    decay_long_ticks = np.arange(0, 100.1, 20)
    decay_tran_ticks = np.arange(-250, 1500.1, 250.0)
    slice_long_ticks = np.arange(-20, 60.1, 20.0)


    # Add line to plot
    slice_long.add_data([fe_data_handler.get_line("SF", 1, Sets.TRANSVERSE, multiplies_y=factor, label=label)], reset_cycler=False)
    slice_long.format_legend()
    slice_long.format_ticks(x_ticks=normalised_ticks, y_ticks=slice_long_ticks)

    decay_long.add_data([fe_data_handler.get_line("SF", 1, Sets.LONGITUDINAL, multiplies_x=x_mult, multiplies_y=factor, label=label)], reset_cycler=False)
    decay_long.format_legend()
    decay_long.format_ticks(x_ticks=normalised_ticks, y_ticks=decay_long_ticks)

    slice_tran.add_data([fe_data_handler.get_line("SF", 2, Sets.TRANSVERSE, multiplies_y=factor, label=label)], reset_cycler=False)
    slice_tran.format_legend()
    slice_tran.format_ticks(x_ticks=normalised_ticks)

    decay_tran.add_data([fe_data_handler.get_line("SF", 2, Sets.LONGITUDINAL, multiplies_x=x_mult, multiplies_y=factor, label=label)], reset_cycler=False)
    decay_tran.format_legend()
    decay_tran.format_ticks(x_ticks=normalised_ticks, y_ticks=decay_tran_ticks)

    sign_multiplier = 1 if "plate" in file_name else -1
    slice_shear.add_data([fe_data_handler.get_line("SF", 3, Sets.TRANSVERSE, multiplies_y=sign_multiplier * factor, label=label)], reset_cycler=False)
    slice_shear.format_legend()
    slice_shear.format_ticks(x_ticks=normalised_ticks)


    path = Path(__file__).parent / "figures"

    figures = [
        (decay_long, "decay_long"),
        (decay_tran, "decay_tran"),
        (slice_long, "slice_long"),
        (slice_tran, "slice_tran"),
        (slice_shear, "slice_shear"),
    ]

    file_extensions = ["png", "eps"]
    for fig, name in figures:
        for extension in file_extensions:
            fig.fig.savefig(path / f"{name}.{extension}")

    return figures
    


def main():
    pass


if __name__ == "__main__":
    main()


# End
    