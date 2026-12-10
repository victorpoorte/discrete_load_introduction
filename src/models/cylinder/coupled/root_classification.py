from dataclasses import dataclass
import numpy as np

@dataclass
class RootTypes:
    REAL = "real"
    COMPLEX = "complex"
    MIXED = "mixed"
    # REPEATED = "repeated"

    @property
    def supported_solutions(self) -> list:
        return [self.COMPLEX, self.MIXED]
        # return [self.COMPLEX]

def classify_out_of_plane_roots(phis: np.ndarray):
    if len(phis) != 8: raise ValueError("Unsupported number of roots")
    if np.all(phis.imag != 0):
        return RootTypes.COMPLEX
    if np.all(phis.imag == 0):
        return RootTypes.REAL
    return RootTypes.MIXED


def main():
    pass


if __name__ == "__main__":
    main()


# End
    