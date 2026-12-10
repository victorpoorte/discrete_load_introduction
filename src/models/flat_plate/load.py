from dataclasses import dataclass


@dataclass
class FlatPlateLoad:
    discrete: float
    longitudinal_stress: float
    transverse_stress: float

@dataclass
class FlatPlateLoadConfiguration:
    load_introduction_width: float
    number_of_loading_points: int