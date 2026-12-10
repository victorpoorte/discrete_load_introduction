from typing import Protocol
import numpy as np

from .trigonometric_argument import trigonometric_term

from .summation import SummationTerm, SummationTerms
from ..support_functions import compute_hoop_stress

from ....models.base_model import BaseDiscreteLoadModel
from .root_classification import classify_out_of_plane_roots
from .compute_roots import compute_phis_i, compute_phis_o
from .symbols import DimensionsSymbols, LaminateSymbols, LoadingSymbols

from .solved_solution_pair import SolvedSolutionPairFactory

class LoadConfiguration(Protocol):
    number_of_loading_points: int
    load_introduction_angle: float

class CylinderGeometry(Protocol):
    radius: float
    length: float

class CylinderLoad(Protocol):
    discrete: float
    pressure: float

class Laminate(Protocol):
    ...


def compute_compatibility_entries(a_matrix, radius):
    a11, a22, a66, a12, a16, a26 = unpack_laminate_abd_matrix(a_matrix)

    beta = (2 * a12 + a66) / a22
    gamma = (a11 / a22)
    zeta = radius * a22

    return beta, gamma, zeta

def unpack_laminate_abd_matrix(matrix):
    entry11 = matrix[0,0]
    entry22 = matrix[1,1]
    entry12 = matrix[0,1]
    entry16 = matrix[0,2]
    entry26 = matrix[1,2]
    entry66 = matrix[2,2]

    return entry11, entry22, entry66, entry12, entry16, entry26

def compute_equilibrium_entries(D_matrix, radius):
    D11, D22, D66, D12, D16, D26 = unpack_laminate_abd_matrix(D_matrix)

    kappa = (2 * D12 + 4 * D66) / D11
    xi = D22 / D11
    eta = radius * D11

    return kappa, xi, eta



class CoupledCylinderModel(BaseDiscreteLoadModel):
    def __init__(self, geometry: CylinderGeometry, load: CylinderLoad, load_configuration: LoadConfiguration, laminate: Laminate, number_summation_terms=180, model_factory=SolvedSolutionPairFactory()) -> None:
        super().__init__(geometry, load, load_configuration, laminate)

        self.number_summation_terms = number_summation_terms

        self.model_factory = model_factory

        # Set up the summation solution
        self._initialise_summation_indices()
        self._compute_trig_terms()

        # Compute equilibrium and compatibility equation terms/factors
        self._compute_compatibility_entries()
        self._compute_equilibrium_entries()

        # Solve the differential equations
        self._compute_in_plane_roots()
        self._compute_out_of_plane_roots()

        # Define and count the solution types
        self._define_solution_types()
        self._count_solution_types()

        # Compute summation terms
        self._compute_summation_terms()


    def __str__(self):
        return "Cylinder-Coupled"

    @property
    def stress_per_section(self):
        return (
            self.load.load
            / (
                self.geometry.radius
                * self.load.load_introduction_angle
                * self.laminate.thickness
                * self.load.number_of_loading_points
            )
        )
    
    @property
    def Ko(self):
        return (
            self.load.discrete
            / (self.laminate.thickness * 2 * np.pi * self.geometry.radius)
        )
    
    @property
    def _common_substitution_terms(self):
        return {
            DimensionsSymbols.length: self.geometry.length,
            LaminateSymbols.beta: self.beta,
            LaminateSymbols.gamma: self.gamma,
            LaminateSymbols.zeta: self.zeta,
            LoadingSymbols.load_introduction_angle: self.load_configuration.load_introduction_angle,
            LoadingSymbols.section_angle: self.load_configuration.load_section_angle,
            LoadingSymbols.number_of_loading_points: self.load_configuration.number_of_loading_points,
            DimensionsSymbols.thickness: self.laminate.thickness,
            DimensionsSymbols.radius: self.geometry.radius,
            LoadingSymbols.discrete_load: self.load.discrete,
            LaminateSymbols.kappa: self.kappa,
            LaminateSymbols.xi: self.xi,
            LaminateSymbols.eta: self.eta,
            # CoordinateSymbols.trig_term: trigonometric_term(DimensionsSymbols.radius, CoordinateSymbols.n, LoadingSymbols.section_angle),
        }
    
    def _initialise_summation_indices(self):
        self._n = np.arange(1, self.number_summation_terms+1)

        return self._n

    def _compute_trig_terms(self):
        self.trig_terms = trigonometric_term(
            self.geometry.radius, self._n, self.load_configuration.load_section_angle
        )

        return self.trig_terms
    
    def _compute_compatibility_entries(self):
        self.beta, self.gamma, self.zeta = compute_compatibility_entries(
            np.linalg.inv(self.laminate.A), self.geometry.radius
        )

        return self.beta, self.gamma, self.zeta
    
    def _compute_equilibrium_entries(self):
        self.kappa, self.xi, self.eta = compute_equilibrium_entries(
            self.laminate.D, self.geometry.radius
        )

        return self.kappa, self.xi, self.eta
    
    def _compute_in_plane_roots(self):
        self.phis_i = compute_phis_i(self.beta, self.gamma, self.trig_terms)

        return self.phis_i
    
    def _compute_out_of_plane_roots(self):
        self.phis_o = compute_phis_o(
            self.beta, self.gamma, self.zeta, self.kappa, self.xi, self.eta, self.trig_terms
        )

        return self.phis_o

    def _define_solution_types(self):
        self.solution_types = [classify_out_of_plane_roots(root) for root in self.phis_o.T]

        return self.solution_types
    
    def _count_solution_types(self):
        self.solution_count = {
            key: self.solution_types.count(key)
            for key in set(self.solution_types)
        }

        return self.solution_count
    
    def print_solution_count(self):
        print("Solution types:", self.solution_count)

        return None

    def print_expected_stress_per_section(self):
        print("Stress per section:", round(self.stress_per_section * 1e-6, 1), " MPa")

        return None

    def _compute_summation_terms(self):

        self.terms = SummationTerms([
            SummationTerm(i, self.model_factory.get(solution_type), phi_i, phi_o, self._common_substitution_terms)
            for i, (phi_i, phi_o, solution_type) in enumerate(zip(self.phis_i.T, self.phis_o.T, self.solution_types), start=1)
        ])

        return self.terms

    def _compute_stress_or_displacement(self, x, theta, stress_function):
        # Ensure x and theta are arrays
        x = np.atleast_1d(x)
        theta = np.atleast_1d(theta)

        # Create a grid for x and theta if necessary
        X, Theta = np.meshgrid(x, theta, indexing="ij")  # Shape: (len(x), len(theta))

        # Reshape trig_terms for broadcasting: (n_terms, 1, 1)
        trig_terms = self.trig_terms[:, np.newaxis, np.newaxis]

        # Automatically adjust output shape by removing unnecessary dimensions
        return np.squeeze(
            stress_function(
                X, Theta, trig_terms, self.terms, self.laminate.thickness
            )
        )
    
    def stress_longitudinal(self, x, theta):
        return (
            self.far_field_longitudinal
            + self._compute_stress_or_displacement(x, theta, _stress_x_function)
        )
    
    def stress_transverse(self, x, theta):
        return self._compute_stress_or_displacement(x, theta, _stress_theta_function)

    def shear(self, x, theta):
        return self._compute_stress_or_displacement(x, theta, _stress_x_theta_function)

    @property
    def far_field_transverse(self):
        return compute_hoop_stress(self.load, self.laminate, self.geometry)



def _stress_x_function(x: np.ndarray, theta: np.ndarray, trig_terms: np.ndarray, summation_terms: SummationTerms, laminate_thickness: float):
    return -np.sum(
        summation_terms.f_x(x)
        * np.cos(trig_terms * theta)
        * (trig_terms ** 2)
        / laminate_thickness,
        axis=0
    )

def _stress_theta_function(x: np.ndarray, theta: np.ndarray, trig_terms: np.ndarray, summation_terms: SummationTerms, laminate_thickness: float):
    return np.sum(
        summation_terms.d2f_dx2(x)
        * np.cos(trig_terms * theta)
        / laminate_thickness,
        axis=0
    )

def _stress_x_theta_function(x: np.ndarray, theta: np.ndarray, trig_terms: np.ndarray, summation_terms: SummationTerms, laminate_thickness: float):
    return np.sum(
        summation_terms.df_dx(x)
        * np.sin(trig_terms * theta)
        * trig_terms
        / laminate_thickness,
        axis=0
    )

def _rotation_longitudinal_function(x: np.ndarray, theta: np.ndarray, trig_terms: np.ndarray, summation_terms: SummationTerms, laminate_thickness: float):
    return np.sum(
            summation_terms.dg_dx(x)
            * np.cos(trig_terms * theta),
            axis=0
        )

def _displacement_function(x: np.ndarray, theta: np.ndarray, trig_terms: np.ndarray, summation_terms: SummationTerms, laminate_thickness: float):
    return np.sum(summation_terms.g_x(x) * np.cos(trig_terms * theta), axis=0)

