import numpy as np
from pathlib import Path

from src.plotters import CompareModels
from src.fe_data_loader import Sets, FEDataLoader
from src.models.cylinder.cylinder_to_plate_conversion import cylinder_to_plate
from clt import Lamina, Layer, TraditionLaminateFactory

from src.models.cylinder.coupled.model import CoupledCylinderModel
from src.models.cylinder.geometry import CylinderGeometry
from src.models.cylinder.uncoupled.model import UncoupledCylinderModel
from src.models.cylinder.loading import CylinderLoad, CylinderLoadConfiguration
from src.models.cylinder.uncoupled.transverse_boundary_resolvers.multi_loaded_plate_resolver import TransverseBoundaryResolver

from src.models.flat_plate.model import FlatPlateModel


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
    coupled_cylinder_model = CoupledCylinderModel(cylinder_geometry, cylinder_load, cylinder_load_config, laminate)
    coupled_cylinder_model.print_solution_count()
    plate_model = FlatPlateModel(*plate_args, laminate, number_summation_terms=300)


    # coupled_cylinder_model.print_solution_count()

    # models = [cylinder_model, coupled_cylinder_model, plate_model]
    # models = [plate_model]
    models = [plate_model]


    # Define if the plotted stresses are to be normalised
    normalise_stresses = True
    normalise_coordinates = True

    x_mult = 1 if normalise_coordinates else length

    compare_models = CompareModels(models, normalise_stress=normalise_stresses)

    # Create plots
    long_decay_plot = compare_models.plot_longitudinal_decay()
    tran_decay_plot = compare_models.plot_transverse_decay()
    tran_slice_plot = compare_models.plot_transverse_slice(x_loc)
    long_slice_plot = compare_models.plot_longitudinal_slice(x_loc)
    shear_slice_plot = compare_models.plot_shear_slice(x_loc)


    # Define FE path and load data
    fe = [
        ("flat_plate", "FE-Flat"),
        ("cylinder_R100000_symmetry_true", "FE-Cylinder"),
        # ("cylinder_R100000_symmetry_false", "FE-Cylinder-No-BC")
    ]
    for file_name, label in fe:
        path_to_file = Path("results", file_name, f"results_{file_name}.csv")
        fe_data_handler = FEDataLoader(path_to_file)


        # Define line variables and extract

        factor = 1 / laminate.thickness
        if normalise_stresses:
            factor /= plate_model.far_field_longitudinal


        normalised_ticks = np.arange(0, 1.01, 0.2)
        stress_ticks = np.arange(-2, 12.01, 2)
        shear_ticks = np.arange(-6, 6.01, 2)

        # Add line to plot
        long_slice_plot.add_data([fe_data_handler.get_line("SF", 1, Sets.TRANSVERSE, multiplies_y=factor, label=label)], reset_cycler=False)
        long_slice_plot.format_legend()
        y_ticks = stress_ticks
        long_slice_plot.format_ticks(x_ticks=normalised_ticks, y_ticks=y_ticks)

        long_decay_plot.add_data([fe_data_handler.get_line("SF", 1, Sets.LONGITUDINAL, multiplies_x=x_mult, multiplies_y=factor, label=label)], reset_cycler=False)
        long_decay_plot.format_legend()
        y_ticks = stress_ticks
        long_decay_plot.format_ticks(x_ticks=normalised_ticks, y_ticks=y_ticks)

        tran_slice_plot.add_data([fe_data_handler.get_line("SF", 2, Sets.TRANSVERSE, multiplies_y=factor, label=label)], reset_cycler=False)
        tran_slice_plot.format_legend()
        y_ticks = stress_ticks
        tran_slice_plot.format_ticks(x_ticks=normalised_ticks, y_ticks=y_ticks)

        tran_decay_plot.add_data([fe_data_handler.get_line("SF", 2, Sets.LONGITUDINAL, multiplies_x=x_mult, multiplies_y=factor, label=label)], reset_cycler=False)
        tran_decay_plot.format_legend()
        y_ticks = stress_ticks
        tran_decay_plot.format_ticks(x_ticks=normalised_ticks, y_ticks=y_ticks)

        sign_multiplier = 1 if "plate" in file_name else -1
        shear_slice_plot.add_data([fe_data_handler.get_line("SF", 3, Sets.TRANSVERSE, multiplies_y=sign_multiplier * factor, label=label)], reset_cycler=False)
        shear_slice_plot.format_legend()
        y_ticks = shear_ticks
        shear_slice_plot.format_ticks(x_ticks=normalised_ticks, y_ticks=y_ticks)


    # Save figures
    path = Path(__file__).parent / "figures"
    extensions = ["eps", "png"]
    figures = [
        (long_decay_plot, "long_decay"),
        (tran_decay_plot, "tran_decay"),
        (long_slice_plot, "long_slice"),
        (tran_slice_plot, "tran_slice"),
        (shear_slice_plot, "shear_slice"),
    ]
    for fig, name in figures:
        for extension in extensions:
            fig.fig.savefig(path / f"{name}.{extension}")


    # long_decay_plot.show()
    


def main():
    pass


if __name__ == "__main__":
    main()


# End
    