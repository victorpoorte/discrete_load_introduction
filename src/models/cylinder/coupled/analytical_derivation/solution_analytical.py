import sympy as sp

from ..symbols import CoordinateSymbols, DimensionsSymbols, LaminateSymbols, LoadingSymbols
from .roots.in_plane import InPlane
from .roots.out_of_plane import OutOfPlane


class SolutionPairAnalytical:

    def __init__(self, in_plane: InPlane, out_of_plane: OutOfPlane, name: str) -> None:
        self._name = name
        self._in_plane = in_plane
        self._out_of_plane = out_of_plane

        # Out of plane displacement function g(x)
        self._g = self._out_of_plane._g_x()

        # Compute far field stress
        self.Ko = LoadingSymbols.discrete_load / (DimensionsSymbols.radius * 2 * sp.pi * DimensionsSymbols.thickness)

        # In plane stress function f(x)
        # SUm of complementary and particular solution
        self._f_c = self._in_plane._f_x_complementary()
        self._f_p = self._out_of_plane._f_x_particular()
        self._f: sp.Symbol = self._f_p + self._f_c

        # Compute derivatives
        self._df_dx = sp.diff(self._f, CoordinateSymbols.x)
        self._dg_dx = sp.diff(self._g, CoordinateSymbols.x)

        # Define the boundary conditions
        self._define_boundary_conditions()

        # Solve for the coefficients
        self._solve_for_coefficients()

        # Substitute the solutions back into the shape functions
        self.f_solved = self._f.subs(self._solved_coefficients)
        self.g_solved = self._g.subs(self._solved_coefficients)

        # Compute derivatives
        self.df_dx_solved = sp.diff(self.f_solved, CoordinateSymbols.x)
        self.d2f_dx2_solved = sp.diff(self.df_dx_solved, CoordinateSymbols.x)

    @property
    def unknown_coefficients(self):
        # The first coefficients are assumed to be one, as these are included
        # in the scaling terms of the summation
        return self._in_plane.Ci + self._out_of_plane.Co
    
    @property
    def number_of_unknowns(self):
        return len(self.unknown_coefficients)

    def _define_boundary_conditions(self):

        # Boundary based on 8th derivative of the compatibility equation
        _8th_derivative_boundary = self._8th_derivative_over_loading_edge_condition()
        # _work_boundary_condition = self._work_boundary_condition()

        self._boundary_conditions = [
            self._integral_over_loading_edge_condition(),
            self._zero_shear_at_loading_edge_condition(),
            self._zero_shear_at_length_condition(),
            self._zero_rotation_at_length_condition(),
            _8th_derivative_boundary,
            # self._zero_rotation_at_loading_edge_condition(),
        ]

        return self._boundary_conditions

    def _zero_rotation_at_loading_edge_condition(self):
        return sp.Eq(self._dg_dx.subs(CoordinateSymbols.x, 0), 0)

    def _zero_rotation_at_length_condition(self):
        return sp.Eq(self._dg_dx.subs(CoordinateSymbols.x, DimensionsSymbols.length), 0)

    def _zero_shear_at_length_condition(self):
        return sp.Eq(self._df_dx.subs(CoordinateSymbols.x, DimensionsSymbols.length), 0)

    def _zero_shear_at_loading_edge_condition(self):
        return sp.Eq(self._df_dx.subs(CoordinateSymbols.x, 0), 0)

    def _8th_derivative_over_loading_edge_condition(self):
        lhs_last_boundary = sp.expand(
            sp.diff(self._f, CoordinateSymbols.x, 4).subs(CoordinateSymbols.x, 0) * CoordinateSymbols.trig_term**4 * LaminateSymbols.gamma
            - sp.diff(self._f, CoordinateSymbols.x, 6).subs(CoordinateSymbols.x, 0) * CoordinateSymbols.trig_term**2 * LaminateSymbols.beta
            + sp.diff(self._f, CoordinateSymbols.x, 8).subs(CoordinateSymbols.x, 0)
            + sp.diff(self._g, CoordinateSymbols.x, 6).subs(CoordinateSymbols.x, 0) / LaminateSymbols.zeta
        )
        last_boundary = sp.Eq(lhs_last_boundary, 0)
        return last_boundary

    def _integral_over_loading_edge_condition(self):
        i = sp.symbols('i', integer=True)
        stress_term = (
            LoadingSymbols.discrete_load
            / (
                LoadingSymbols.number_of_loading_points
                * DimensionsSymbols.radius
                * LoadingSymbols.load_introduction_angle
                * DimensionsSymbols.thickness
            )
            - self.Ko
        )
        rhs = (
            2 * stress_term / CoordinateSymbols.trig_term
            * sp.sin(
                CoordinateSymbols.trig_term
                * LoadingSymbols.load_introduction_angle
                / 2
            ) * sp.Sum(
                sp.cos(CoordinateSymbols.trig_term * i * LoadingSymbols.section_angle),
                (i, 0, LoadingSymbols.number_of_loading_points-1)
            )
        )
        # rhs = (
        #     2 / CoordinateSymbols.trig_term
            
        #     * (
        #         LoadingSymbols.discrete_load * (
        #         LoadingSymbols.number_of_loading_points
        #         * DimensionsSymbols.radius
        #         * LoadingSymbols.load_introduction_angle
        #         * DimensionsSymbols.thickness
        #     ) - self.Ko
        #     ) * sp.sin(
        #         CoordinateSymbols.trig_term
        #         * LoadingSymbols.load_introduction_angle
        #         / 2
        #     ) * sp.Sum(
        #         sp.cos(CoordinateSymbols.trig_term * i * LoadingSymbols.section_angle),
        #         (i, 0, LoadingSymbols.number_of_loading_points-1)
        #     )
        # )
        # lhs = -self._f.subs(CoordinateSymbols.x, 0) * sp.pi * CoordinateSymbols.trig_term**2

        # rhs = (
        #     LoadingSymbols.discrete_load
        #     / (
        #         LoadingSymbols.number_of_loading_points
        #         * DimensionsSymbols.radius
        #         * LoadingSymbols.load_introduction_angle
        #         * CoordinateSymbols.trig_term
        #         * DimensionsSymbols.thickness
        #     ) * sp.Sum(
        #         (
        #             sp.sin(CoordinateSymbols.trig_term * (i * LoadingSymbols.section_angle + LoadingSymbols.load_introduction_angle / 2))
        #         ) - (
        #             sp.sin(CoordinateSymbols.trig_term * (i * LoadingSymbols.section_angle - LoadingSymbols.load_introduction_angle / 2))
        #         ),
        #         (i, 0, LoadingSymbols.number_of_loading_points-1)
        #     )
        # )
        # lhs = -self._f.subs(CoordinateSymbols.x, 0) * sp.pi * CoordinateSymbols.trig_term**2
        lhs = (
            -self._f.subs(CoordinateSymbols.x, 0)
            * CoordinateSymbols.trig_term ** 2
            / DimensionsSymbols.thickness
            * sp.pi
        )
        
        return sp.Eq(lhs - rhs, 0)

    def _solve_for_coefficients(self):

        # Check the number of variables is less or equal than number of 
        # boundary conditions
        no_of_boundary_conditions = len(self._boundary_conditions)

        print(f"Solving for {self._name} solution pair")
        print(f"No. BCs: {no_of_boundary_conditions}\tNo. Unk.: {self.number_of_unknowns}")
        if no_of_boundary_conditions < self.number_of_unknowns:
            raise ValueError(
                "Number of boundary conditions is less then number of variables..."
            )

        # Not all boundary conditions may be needed, this depends on the 
        # number of coefficients
        active_boundaries = self._boundary_conditions[:self.number_of_unknowns]

        # Initialize counter and dictionary for factors
        key_format = "MyKey{index}"
        i = 0
        factors = {}
        simplified_boundaries = []

        # Iterate over each boundary condition
        for bc in active_boundaries:

            rhs = bc.rhs
            lhs = sp.expand(bc.lhs).collect(self.unknown_coefficients)

            independent_term, _ = lhs.as_independent(*self.unknown_coefficients, as_Add=True)

            if independent_term not in (0, 1) and independent_term not in factors:
                factors[independent_term] = sp.symbols(key_format.format(index=i))
                i += 1

            for coeff in self.unknown_coefficients:
                # Extract the coefficient of the undetermined coefficient `coeff`
                factor = lhs.coeff(coeff)
                if factor not in (0, 1) and factor not in factors:
                    factors[factor] = sp.symbols(key_format.format(index=i))
                    i += 1
                
            # Substitute simplifications
            lhs = lhs.subs(factors)
            
            # Append the modified boundary condition to the simplified list
            simplified_boundaries.append(sp.Eq(lhs, rhs))

        # Solve the simplified system
        simplified_solution = sp.solve(simplified_boundaries, self.unknown_coefficients)

        # Substitute back the original factors
        self._solved_coefficients = {
            key: val.subs({v: k for k, v in factors.items()})
            for key, val in simplified_solution.items()
        }

        return self._solved_coefficients

    def _work_boundary_condition(self):
        airy_stress = self._f * sp.cos(CoordinateSymbols.trig_term * CoordinateSymbols.theta)
        N_x = sp.diff(airy_stress, CoordinateSymbols.x, 2)
        N_theta = sp.diff(airy_stress, CoordinateSymbols.theta, 2)
        N_x_theta = sp.diff(airy_stress, CoordinateSymbols.x, CoordinateSymbols.theta)
        work = sp.integrate(sp.expand(
            N_x * sp.diff(self._g, CoordinateSymbols.x)
            + N_theta * sp.diff(self._g, CoordinateSymbols.theta)
            + N_x_theta * sp.diff(self._g, CoordinateSymbols.x, CoordinateSymbols.theta)),
            (CoordinateSymbols.x, 0, DimensionsSymbols.length),
            (CoordinateSymbols.theta, 0, 2 * sp.pi)
        )

        return sp.Eq(work, 0)

    @property
    def functions_to_write(self):
        return [
            ("f_x", self.f_solved),
            ("g_x",  self.g_solved),
            ("df_dx",  self.df_dx_solved),
            ("d2f_dx2",  self.d2f_dx2_solved),
        ]
    
# End
    