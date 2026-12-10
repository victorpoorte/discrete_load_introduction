from dataclasses import dataclass


@dataclass
class LoadConfiguration:
    load_introduction_width: float
    number_of_loading_points: float
    left_first_load_offset: float
    load_spacing: float