from dataclasses import dataclass
import numpy as np
from pathlib import Path
from plotting import Line, SingleFigure
import matplotlib.pyplot as plt
from .models.base_model import BaseDiscreteLoadModel


class StressPlotter:
    def __init__(
        self,
        model: BaseDiscreteLoadModel,
        coordinate_steps: int = 1000,
        normalise_coords: bool = True,
        normalise_stress: bool = True,
        stress_unit: str = "MPa",
        label: str = "Stress",
        plot_far_field: bool = True,
    ):
        
        # Store initialisation arguments
        self.model = model
        self.trans_loc = model.geometry.transverse_extraction_location
        self.coordinate_steps = coordinate_steps
        self.label = label
        self.plot_far_field = plot_far_field

        # Define sampling coordinates
        self.trans_coords = model.geometry.create_transverse_coords(coordinate_steps)
        self.long_coords = model.geometry.create_long_coords(coordinate_steps)

        # Define value normalisers
        Pa2MPa = 1e-6
        self.stress_normaliser = (
            Pa2MPa if not normalise_stress else 1 / self.model.far_field_longitudinal
        )

        self.trans_coords_plotting = self.trans_coords if not normalise_coords else np.linspace(0, 1, coordinate_steps)
        self.long_coords_plotting = self.long_coords if not normalise_coords else np.linspace(0, 1, coordinate_steps)
        # self.trans_normaliser = (
        #     1 if not normalise_coords else 1 / self.model.geometry.coords_normaliser_trans
        # )
        # self.long_normaliser = (
        #     1 if not normalise_coords else 1 / self.model.geometry.coords_normaliser_long
        # )

        # Define units and labels
        self.x_label_long = "Long. Coordinate [m]" if not normalise_coords else "Normalised Long. Coordinate [-]"
        self.x_label_trans = "Trans. Coordinate [m]" if not normalise_coords else "Normalised Trans. Coordinate [-]"
        self.normalised_label = "" if not normalise_stress else "Normalised "
        self.stress_unit = stress_unit if not normalise_stress else "-"

    def _add_far_field_line(self, coords, far_field_val):
        return Line(coords, np.ones_like(coords) * far_field_val * self.stress_normaliser, "Far Field")

    def plot_longitudinal_decay(self) -> SingleFigure:
        stress = self.model.stress_longitudinal(self.long_coords, self.trans_loc).flatten()
        lines = [Line(self.long_coords_plotting, stress * self.stress_normaliser, self.label)]
        if self.plot_far_field:
            lines.append(self._add_far_field_line(self.long_coords_plotting, self.model.far_field_longitudinal))
        
        return SingleFigure(lines, self.x_label_long, f"{self.normalised_label}Long. Stress [{self.stress_unit}]")
    
    def _plot_figure(self, data, x_label, y_label):
        return SingleFigure(data, x_label, y_label)

    def plot_transverse_decay(self) -> SingleFigure:
        stress = self.model.stress_transverse(self.long_coords, self.trans_loc).flatten()
        lines = [Line(self.long_coords_plotting, stress * self.stress_normaliser, self.label)]
        if self.plot_far_field:
            lines.append(self._add_far_field_line(self.long_coords_plotting, self.model.far_field_transverse))

        return SingleFigure(lines, self.x_label_long, f"{self.normalised_label}Trans. Stress [{self.stress_unit}]")

    def plot_transverse_slice(self, slice_location: float) -> SingleFigure:
        stress = self.model.stress_transverse(slice_location, self.trans_coords).flatten()
        lines = [Line(self.trans_coords_plotting, stress * self.stress_normaliser, self.label)]
        
        return SingleFigure(lines, self.x_label_trans, f"{self.normalised_label}Trans. Stress [{self.stress_unit}]")

    def plot_longitudinal_slice(self, slice_location: float) -> SingleFigure:
        stress = self.model.stress_longitudinal(slice_location, self.trans_coords).flatten()
        lines = [Line(self.trans_coords_plotting, stress * self.stress_normaliser, self.label)]
        
        return SingleFigure(lines, self.x_label_trans, f"{self.normalised_label}Long. Stress [{self.stress_unit}]")

    def plot_shear_slice(self, slice_location: float) -> SingleFigure:
        stress = self.model.shear(slice_location, self.trans_coords).flatten()
        lines = [Line(self.trans_coords_plotting, stress * self.stress_normaliser, self.label)]
        
        return SingleFigure(lines, self.x_label_trans, f"{self.normalised_label}Shear Stress [{self.stress_unit}]")
    
    def plot_contour(self, function: callable, long_max: float = 0.2, long_step: float = 0.05):

        Pa2MPa = 1e-6

        X, Y = np.meshgrid(self.trans_coords_plotting, self.long_coords_plotting)
        Z = np.zeros_like(X)
        for i, y in enumerate(self.long_coords):
            for j, x in enumerate(self.trans_coords):
                Z[i, j] = function(y, x).real

        y_ticks = np.arange(0, long_max+long_step, long_step)

        plt.figure()
        fig, ax = plt.subplots()
        CS = ax.contourf(X, Y, Z * Pa2MPa)
        ax.set_xlabel("Normalised Trans. Coordinate [-]")
        ax.set_ylabel("Normalised Long. Coordinate [-]")
        ax.set_yticks(y_ticks)
        ax.set_ylim((y_ticks[0], y_ticks[-1]))
        cbar = fig.colorbar(CS)
        cbar.ax.set_ylabel("Stress [MPa]")
        fig.tight_layout()
        
        return fig





class CompareModels:
    def __init__(self, models: list[BaseDiscreteLoadModel], steps: int = int(1e3), normalise_stress: bool = True, normalise_coordinates: bool = True, stress_factor: float = None) -> None:
        
        self.models = models
        self.steps = steps

        self.normalised_coordinates = np.linspace(0, 1, self.steps)

        self.normalise_stress = normalise_stress
        self.normalise_coordinates = normalise_coordinates
        self.stress_factor = stress_factor
  
    def _create_coord_label(self, axis: str) -> str:
        return f"{"Normalised " if self.normalise_coordinates else ""}{axis} Coordinate [{"-" if self.normalise_coordinates else "m"}]"
    
    def _create_stress_label(self, stress: str) -> str:
        return f"{"Normalised " if self.normalise_stress else ""}{stress} Stress [{"-" if self.normalise_stress else "MPa"}]"
    
    @property
    def long_coord_label(self):
        return  self._create_coord_label("Long.")
    
    @property
    def trans_coord_label(self):
        return self._create_coord_label("Trans.")
    
    
    @property
    def long_stress_label(self):
        return  self._create_stress_label("Long.")
    
    @property
    def trans_stress_label(self):
        return self._create_stress_label("Trans.")
    
    @property
    def shear_stress_label(self):
        return  self._create_stress_label("Shear")

    def plot_longitudinal_decay(self):
        lines = list()
        for m in self.models:
            long_coords = m.geometry.create_long_coords(self.steps)
            stresses = m.stress_longitudinal(long_coords, m.geometry.transverse_extraction_location)
            if self.stress_factor is not None:
                stresses *= self.stress_factor
            if self.normalise_stress:
                stresses /= m.Ko
            xs = long_coords if not self.normalise_coordinates else self.normalised_coordinates
            lines.append(Line(xs, stresses, m))
        
        return SingleFigure(lines, self.long_coord_label, self.long_stress_label)

    def plot_transverse_decay(self):
        lines = list()
        for m in self.models:
            long_coords = m.geometry.create_long_coords(self.steps)
            stresses = m.stress_transverse(long_coords, m.geometry.transverse_extraction_location).flatten()
            if self.stress_factor is not None:
                stresses *= self.stress_factor
            if self.normalise_stress:
                stresses /= m.Ko
            xs = self.normalised_coordinates if self.normalise_coordinates else long_coords
            lines.append(Line(xs, stresses, m))
        
        return SingleFigure(lines, self.long_coord_label, self.trans_stress_label)

    def plot_transverse_slice(self, slice_locations: float) -> SingleFigure:
        lines = list()
        for m in self.models:
            trans_coords = m.geometry.create_transverse_coords(self.steps)
            stresses = m.stress_transverse(slice_locations, trans_coords).flatten()
            if self.stress_factor is not None:
                stresses *= self.stress_factor
            if self.normalise_stress:
                stresses /= m.Ko
            xs = trans_coords if not self.normalise_coordinates else self.normalised_coordinates
            lines.append(Line(xs, stresses, m))
        
        return SingleFigure(lines, self.trans_coord_label, self.trans_stress_label)

    def plot_longitudinal_slice(self, slice_locations: float) -> SingleFigure:
        lines = list()
        for m in self.models:
            trans_coords = m.geometry.create_transverse_coords(self.steps)
            stresses = m.stress_longitudinal(slice_locations, trans_coords).flatten()
            if self.stress_factor is not None:
                stresses *= self.stress_factor
            if self.normalise_stress:
                stresses /= m.Ko
            xs = trans_coords if not self.normalise_coordinates else self.normalised_coordinates
            lines.append(Line(xs, stresses, m))

        return SingleFigure(lines, self.trans_coord_label, self.long_stress_label)

    def plot_shear_slice(self, slice_locations: float) -> SingleFigure:
        lines = list()
        for m in self.models:
            trans_coords = m.geometry.create_transverse_coords(self.steps)
            stresses = m.shear(slice_locations, trans_coords).flatten()
            if self.stress_factor is not None:
                stresses *= self.stress_factor
            if self.normalise_stress:
                stresses /= m.Ko
            xs = trans_coords if not self.normalise_coordinates else self.normalised_coordinates
            lines.append(Line(xs, stresses, m))

        return SingleFigure(lines, self.trans_coord_label, self.shear_stress_label)

@dataclass
class PlotTicks:
    decay_long: np.ndarray[int, float]
    decay_tran: np.ndarray
    slice_long: np.ndarray
    slice_tran: np.ndarray
    slice_shear: np.ndarray

    @property
    def ticks(self) -> list[np.ndarray]:
        return [self.decay_long, self.decay_tran, self.slice_long, self.slice_tran, self.slice_shear]

def plot_discrete_loaded_part(model: BaseDiscreteLoadModel, slice_locations: float, path: Path, plot_ticks: PlotTicks, file_extensions: list[str]=["png", "eps"], x_ticks: np.ndarray = np.arange(0, 1.1, 0.2), normalise_stress: bool = False):
    
    plotter = StressPlotter(model, normalise_stress=normalise_stress)

    decay_long = plotter.plot_longitudinal_decay()
    decay_tran = plotter.plot_transverse_decay()
    # slice_long = plotter.plot_longitudinal_slice(transverse_slice_location)
    # slice_tran = plotter.plot_transverse_slice(transverse_slice_location)
    # slice_shear = plotter.plot_shear_slice(transverse_slice_location)

    figures: list[tuple[SingleFigure, str]] = [
        (decay_long, "decay_long"),
        (decay_tran, "decay_tran"),
        # (slice_long, "slice_long"),
        # (slice_tran, "slice_tran"),
        # (slice_shear, "slice_shear"),
    ]
    for (fig, slice_name), y_ticks in zip(figures, plot_ticks.ticks):
        fig.format_ticks(x_ticks=x_ticks, y_ticks=y_ticks)
        for extension in file_extensions:
            fig.fig.tight_layout()
            fig.fig.savefig(path / f"{slice_name}.{extension}")
            plt.close(fig.fig)

    # slice_locations = [5e-3, 10e-3, 20e-3, 40e-3, 80e-3]
    slice_plots = [
        ("long", plotter.plot_longitudinal_slice),
        ("trans", plotter.plot_transverse_slice),
        ('shear', plotter.plot_shear_slice),
    ]
    for slice_location in slice_locations:
        for i, (slice_name, plot_function) in enumerate(slice_plots):
            fig = plot_function(slice_location)
            for extension in file_extensions:
                file_name = f"slice_{slice_name}_x{slice_location*1e3:.0f}.{extension}"
                fig = plot_function(slice_location)
                y_ticks = plot_ticks.ticks[2+i]
                fig.format_ticks(x_ticks=x_ticks, y_ticks=y_ticks)
                fig.fig.savefig(path / file_name)
                plt.close(fig.fig)

    # contours = [
    #     ("long", model.stress_longitudinal),
    #     ("trans", model.stress_transverse),
    #     ('shear', model.shear)
    # ]
    # for direction, stress_function in contours:
    #     fig = plotter.plot_contour(stress_function)
    #     slice_name = f"contour_{direction}"
    #     for extension in file_extensions:
    #         fig.savefig(path / f"{slice_name}.{extension}")
    #         plt.close(fig)

    return figures