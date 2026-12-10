from pathlib import Path

import numpy as np

from plotting import SingleFigure
from src.fe_data_loader import FEDataLoader, Sets


def perform_analysis():
    
    # Performed analysis settings
    symmetry = ["true", "false"]
    radii = ["250", "500", "1000"]

    # Figure settings
    x_ticks = np.arange(0, 1.1, 0.2)
    y_ticks = np.arange(0, 500.1, 100.0)
    x_label = "Normalised Long. Coordinate [-]"
    y_label = "Longitudinal Stress [MPa]"
    
    # Laminate settings, to convert Nx to sigma_x
    layer_thickness = 0.1905
    no_layers = 3
    laminate_thickness = layer_thickness * no_layers
    y_factor = 1 / laminate_thickness

    variable = "SF"
    direction = 1
    extraction_set = Sets.LONGITUDINAL

    # Settings and variables for plotting
    path = Path(__file__).parent / "figures"
    extensions = ["png", "eps"]

    # Loop over symmetries
    for sym in symmetry:
        fig = create_figure(sym, radii, x_ticks, y_ticks, x_label, y_label, y_factor, variable, direction, extraction_set)

        file_name = f"{variable}{direction}_{extraction_set}_SYM_{sym}"

        for extension in extensions:
            fig.fig.savefig(path / f"{file_name}.{extension}")

    extraction_set = Sets.TRANSVERSE
    y_ticks = np.arange(-150, 150.1, 50.0)
    x_label = "Normalised Trans. Coordinate [-]"
    file_name = f"{variable}{direction}_{extraction_set}"
    
    # Loop over symmetries
    for sym in symmetry:
        fig = create_figure(sym, radii, x_ticks, y_ticks, x_label, y_label, y_factor, variable, direction, extraction_set)

        file_name = f"{variable}{direction}_{extraction_set}_SYM_{sym}"

        for extension in extensions:
            fig.fig.savefig(path / f"{file_name}.{extension}")

    # fig.show()

def create_figure(symmetry, radii, x_ticks, y_ticks_long, x_label, y_label, y_factor, variable, direction, extraction_set):
    fe = [
        (f"cylinder_R{r}_symmetry_{symmetry}", f"R: {r} mm")
        for r in radii
    ]
    lines = [
        FEDataLoader(
            Path("results", file_name, f"results_{file_name}.csv")
        ).get_line(
            variable, direction, extraction_set, multiplies_y=y_factor, label=label
        )
        for file_name, label in fe
    ]

    # Create figure
    return SingleFigure(lines, x_label, y_label, x_ticks=x_ticks, y_ticks=y_ticks_long)


# End