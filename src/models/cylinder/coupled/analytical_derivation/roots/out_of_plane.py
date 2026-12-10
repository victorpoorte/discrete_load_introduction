 
from abc import abstractmethod
import sympy as sp
import numpy as np

from ...symbols import CoordinateSymbols, LaminateSymbols

class OutOfPlane:
    Co: tuple
    us: tuple
    
    @abstractmethod
    def _g_x(self):
        pass
    
    @abstractmethod
    def f_x_particular(self):
        pass
    
    @abstractmethod
    def _get_undetermined_coefficients(self):
        pass
    
    @abstractmethod
    def _f_x_particular(self):
        pass

    @abstractmethod
    def _assumed_particular_solution(self):
        pass

    @abstractmethod
    def _get_undetermined_coefficient_factors(self):
        pass

    @abstractmethod
    def fill_g_x_variables(self):
        pass

    @abstractmethod
    def define_variables_to_substitute(self, phi):
        pass

    def _determine_undetermined_coefficients(self):

        compatibility_equation = self._determine_compatibility_equation()

        terms = self._get_undetermined_coefficient_factors()
        coeff_eqs = sp.collect(compatibility_equation, terms, evaluate=False)
        equations = [sp.Eq(coeff, 0) for coeff in coeff_eqs.values()]
        coefficients = sp.solve(equations, self.us)

        return coefficients

    def _determine_compatibility_equation(self):

        # Out of plane displacement function
        g_x = self._g_x()

        # In plane stress function and its derivatives 
        f_x = self._assumed_particular_solution()
        d2f_dx2 = sp.diff(f_x, CoordinateSymbols.x, 2)
        d4f_dx4 = sp.diff(f_x, CoordinateSymbols.x, 4)

        compatibility_equation = sp.expand(
            f_x * CoordinateSymbols.trig_term**2 * LaminateSymbols.gamma
            -d2f_dx2 * CoordinateSymbols.trig_term**2 * LaminateSymbols.beta
            +d4f_dx4
            + g_x / LaminateSymbols.zeta
        )
        
        return compatibility_equation

    def _f_x_particular(self):
        f_x = self._assumed_particular_solution()
        u = self._determine_undetermined_coefficients()
        
        return f_x.subs(u)
    
    def _g_x(self):
        return sum(
            self.Co[i] * factor
            for i, factor in enumerate(
                self._get_undetermined_coefficient_factors()
            )
        )

    def _assumed_particular_solution(self):
        return sum(
            self.us[i] * factor
            for i, factor in enumerate(
                self._get_undetermined_coefficient_factors()
            )
        )

class OutOfPlaneComplexNoImaginary(OutOfPlane):
    """Note that the complex parts are neglected in this phase"""
    lambdas: tuple = sp.symbols("lambda0:2")
    Co: tuple = sp.symbols("Co0:2")
    us = sp.symbols("u0:2")

    def _get_undetermined_coefficient_factors(self):
        return [sp.exp(root * CoordinateSymbols.x) for root in self.lambdas]

    def define_variables_to_substitute(self, phi):
        lambdas = phi[(phi.real < 0) & (phi.imag < 0)].real
        return {self.lambdas[i]: root for i, root in enumerate(lambdas)}

class OutOfPlaneMixedNoImaginary(OutOfPlane):
    """Note that the complex parts are neglected in this phase"""
    lambdas: tuple = sp.symbols("lambda0:1")
    phis: tuple = sp.symbols("phi_o0:2")
    terms: int = 3
    Co: tuple = sp.symbols(f"Co0:{terms}")
    us = sp.symbols(f"u0:{terms}")

    def _get_undetermined_coefficient_factors(self):
        real_part = [sp.exp(root * CoordinateSymbols.x) for root in self.phis]
        complex_part = [sp.exp(self.lambdas[0] * CoordinateSymbols.x)]

        return real_part + complex_part

    def define_variables_to_substitute(self, phi):
        real_negative_roots = phi[np.logical_and(phi.imag == 0, phi.real < 0)].real
        real = {self.phis[i]: root for i, root in enumerate(real_negative_roots)}
        negative_complex_roots = phi[np.logical_and(phi.real < 0, phi.imag < 0)][0].real
        complex = {self.lambdas[0]: negative_complex_roots}
        return {**real, **complex}

