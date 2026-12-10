from ..analytical_derivation.roots.solution_pair_factory import define_solution_pair
from ..analytical_derivation.solution_analytical import SolutionPairAnalytical
from ..analytical_derivation.solution_writer import write_solution
from ..root_classification import RootTypes


def solve():
    for root_type in RootTypes().supported_solutions:
        solution = SolutionPairAnalytical(*define_solution_pair(root_type), root_type)
        write_solution(root_type, solution)

# End