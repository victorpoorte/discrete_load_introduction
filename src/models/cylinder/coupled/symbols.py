from dataclasses import dataclass
import sympy as sp

PATH_2_SYMBOLS = ["src", "models", "cylinder", "coupled", "symbols"]

@dataclass
class CoordinateSymbols:
    x: sp.Symbol = sp.symbols('x')          # Lengthwise coordinate
    theta: sp.Symbol = sp.symbols('theta')  # Angular coordinate
    trig_term: sp.Symbol = sp.symbols('trig_term')          # Trigonometric term
    n: sp.Symbol = sp.symbols("n")

@dataclass
class DimensionsSymbols:
    length: sp.Symbol = sp.symbols("length")          # Length of the tank, half is taken due to lengthwise symmetry
    radius: sp.symbols = sp.symbols("radius")         # Tank radius
    thickness: sp.symbols = sp.symbols("thickness")      # Laminate thickness

@dataclass
class LoadingSymbols:
    discrete_load: sp.Symbol = sp.symbols("discrete_load")          # Total load applied to cylinder
    number_of_loading_points: sp.Symbol = sp.symbols("number_of_loading_points")
    load_introduction_angle: sp.Symbol = sp.symbols("load_introduction_angle")
    section_angle: sp.Symbol = sp.symbols("section_angle")

@dataclass
class LaminateSymbols:
    # These are the symbols used to simplify the compatibility and equilibrium equations
    beta: sp.Symbol = sp.symbols("beta")
    gamma: sp.Symbol = sp.symbols("gamma")
    zeta: sp.Symbol = sp.symbols("zeta")
    kappa: sp.Symbol = sp.symbols("kappa")
    xi: sp.Symbol = sp.symbols("xi")
    eta: sp.Symbol = sp.symbols("eta")

@dataclass
class InPlaneFunctionSymbols:
    phi: sp.Symbol = sp.symbols("Phi")      # Solution roots
    Ci: sp.Symbol = sp.symbols("Ci")        # Summation scaling terms

@dataclass
class SolutionSymbols:
    Phi0: sp.Symbol = sp.symbols("Phi0")      # Solution roots
    lambda0: sp.Symbol = sp.symbols("lambda0")      # Solution roots
    lambda1: sp.Symbol = sp.symbols("lambda1")      # Solution roots
    phi_o0: sp.Symbol = sp.symbols("phi_o0")      # Solution roots
    phi_o1: sp.Symbol = sp.symbols("phi_o1")      # Solution roots


SYMBOL_OPTIONS = [CoordinateSymbols(), DimensionsSymbols(), LoadingSymbols(), LaminateSymbols(), SolutionSymbols()]

# End
    