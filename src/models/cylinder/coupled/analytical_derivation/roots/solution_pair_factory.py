from ...root_classification import RootTypes

from .in_plane import InPlane, InPlaneRepeated
from .out_of_plane import OutOfPlane, OutOfPlaneComplexNoImaginary, OutOfPlaneMixedNoImaginary



def define_solution_pair(solution_type: str) -> tuple[InPlane, OutOfPlane]:
    if solution_type == RootTypes.COMPLEX:
        return InPlaneRepeated(), OutOfPlaneComplexNoImaginary()
    if solution_type == RootTypes.MIXED:
        return InPlaneRepeated(), OutOfPlaneMixedNoImaginary()