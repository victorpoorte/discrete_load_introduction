from pathlib import Path
import pandas as pd
from plotting import Line

class Sets:
    LONGITUDINAL = "LONGITUDINAL-1"
    TRANSVERSE = "TRAVERSE"

class Columns:
    SET = "path_name"
    IP = "ip"
    LOCATION = "location"
    VARIABLE = "variable"
    VALUE = "value"

class FEDataLoader:
    def __init__(self, path: Path):
        self.df = pd.read_csv(path)

    def get_line(self, variable: str, direction: str, set_name: str, multiplies_x: float = 1, multiplies_y: float=1, label: str = "FE") -> Line:
        mask = (
            (self.df[Columns.SET] == set_name) &
            (self.df[Columns.VARIABLE] == f"{variable}{direction}")
        )
        masked = self.df[mask]
        return Line(masked[Columns.LOCATION].values * multiplies_x, masked[Columns.VALUE].values * multiplies_y, label)