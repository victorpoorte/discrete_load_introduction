import matplotlib.pyplot as plt

def main():

    # from src.models.cylinder.coupled.analytical_derivation.solve_system import solve

    # solve()

    import analysis.cylinder_coupled_zero_poisson.main as analysis_file
    import analysis.cylinder_coupled_zero_poisson.settings_m as settings

    # import analysis.plate_biaxial.settings_m as settings
    # import analysis.plate_biaxial.main as analysis_file

    config = dict()
    config["geometry"] = settings.GEOMETRY
    config["load"] = settings.LOAD
    config["load_configuration"] = settings.LOAD_CONFIGURATION
    config["material"] = settings.MATERIAL
    config["laminate"] = settings.LAMINATE
    config["data_extraction"] = settings.EXTRACTION
    analysis_file.perform_analysis(config)

    # plt.show()

    # from analysis.analyse_transverse_integration_function import perform_analysis

    # perform_analysis()

if __name__ == "__main__": 
    main()


# End
