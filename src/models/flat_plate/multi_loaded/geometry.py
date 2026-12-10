from dataclasses import dataclass
from ..geometry import FlatPlateGeometry


@dataclass
class MultiLoadedFlatPlateGeometry(FlatPlateGeometry):
    number_of_loading_points: int
    load_spacing: float

    @property
    def _load_span(self):
        # Defines the total length of the loading points
        return (
            self.load_width * self.number_of_loading_points
            + self.load_spacing * (self.number_of_loading_points - 1)
        )

    @property
    def left_first_load_offset(self):
        return (self.width - self._load_span) / 2
    