from typing import Protocol
import numpy as np
from abc import ABC, abstractmethod


class Laminate(Protocol):
    thickness: float
    A: np.ndarray
    D: np.ndarray


class Geometry(Protocol):
    transverse_extraction_location: float
    coords_normaliser_trans: float
    coords_normaliser_long: float

    def create_transverse_coords(self, steps: int) -> np.ndarray:
        ...
    def create_long_coords(self, steps: int) -> np.ndarray:
        ...

class LoadConfiguration(Protocol):
    ...

class Load(Protocol):
    ...



class BaseDiscreteLoadModel(ABC):
    Ko: float

    def __init__(self, geometry: Geometry, load: Load, load_configuration: LoadConfiguration, laminate: Laminate,) -> None:
        self.geometry = geometry
        self.laminate = laminate
        self.load = load
        self.load_configuration = load_configuration


    @property
    def far_field_longitudinal(self) -> float:
        return self.Ko

    @property
    @abstractmethod
    def far_field_transverse(self) -> float:
        ...

    @abstractmethod
    def stress_longitudinal(self, long_coord: float, trans_coord: float) -> np.ndarray:
        ...

    @abstractmethod
    def stress_transverse(self, long_coord: float, trans_coord: float) -> np.ndarray:
        ...

    @abstractmethod
    def shear(self, long_coord: float, trans_coord: float) -> np.ndarray:
        ...