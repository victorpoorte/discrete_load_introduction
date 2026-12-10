
from abc import abstractmethod
import sympy as sp

from ...symbols import CoordinateSymbols, InPlaneFunctionSymbols


class InPlane:
    phi: tuple
    Ci: tuple
    
    @abstractmethod
    def _f_x_complementary(self):
        pass

    @abstractmethod
    def fill_f_x_variables(self):
        pass

    @abstractmethod
    def define_variables_to_substitute(self, phi):
        pass

class InPlaneRepeated(InPlane):
    phi: tuple = sp.symbols(f"{InPlaneFunctionSymbols.phi.name}0")
    Ci: tuple = sp.symbols(f"{InPlaneFunctionSymbols.Ci.name}0:2")
    
    def _f_x_complementary(self):
        return sum([
            Ci
            * CoordinateSymbols.x**i
            * sp.exp(self.phi * CoordinateSymbols.x)
            for i, Ci in enumerate(self.Ci)
        ])
    
    def define_variables_to_substitute(self, phi):
        return {self.phi: -abs(phi[0].real)}

