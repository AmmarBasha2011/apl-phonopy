"""مولّد تلقائياً — مكتبة phonopy لـ APL.

حسابات الفونونات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية phonopy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PHONOPY_FUNCS = {
    "فونون_ابي_جرونيسين_فونوبي_جرونيسين": "phonopy.api_gruneisen.PhonopyGruneisen",
    "فونون_ابي_جرونيسين_فونوبي_جرونيسين_اكتب_هدف_5_ميش": "phonopy.api_gruneisen.PhonopyGruneisen.write_hdf5_mesh",
    "فونون_ابي_جرونيسين_فونوبي_جرونيسين_اكتب_يامل_باند_ستروكتور": "phonopy.api_gruneisen.PhonopyGruneisen.write_yaml_band_structure",
    "فونون_ابي_جرونيسين_فونوبي_جرونيسين_اكتب_يامل_ميش": "phonopy.api_gruneisen.PhonopyGruneisen.write_yaml_mesh",
    "فونون_ابي_جرونيسين_فونوبي_جرونيسين_بلوت_باند_ستروكتور": "phonopy.api_gruneisen.PhonopyGruneisen.plot_band_structure",
    "فونون_ابي_جرونيسين_فونوبي_جرونيسين_بلوت_ميش": "phonopy.api_gruneisen.PhonopyGruneisen.plot_mesh",
    "فونون_ابي_جرونيسين_فونوبي_جرونيسين_جلب_باند_ستروكتور": "phonopy.api_gruneisen.PhonopyGruneisen.get_band_structure",
    "فونون_ابي_جرونيسين_فونوبي_جرونيسين_جلب_فونون": "phonopy.api_gruneisen.PhonopyGruneisen.get_phonon",
    "فونون_ابي_جرونيسين_فونوبي_جرونيسين_جلب_ميش": "phonopy.api_gruneisen.PhonopyGruneisen.get_mesh",
    "فونون_ابي_جرونيسين_فونوبي_جرونيسين_ضبط_باند_ستروكتور": "phonopy.api_gruneisen.PhonopyGruneisen.set_band_structure",
    "فونون_ابي_جرونيسين_فونوبي_جرونيسين_ضبط_ميش": "phonopy.api_gruneisen.PhonopyGruneisen.set_mesh",
    "فونون_ابي_فونوبي_ضبط_بيانات_إلى_فونوبي_يامل": "phonopy.api_phonopy.set_data_to_phonopy_yaml",
    "فونون_ابي_فونوبي_فونوبي": "phonopy.api_phonopy.Phonopy",
    "فونون_ابي_فونوبي_فونوبي_إلى_فونوبي_يامل": "phonopy.api_phonopy.Phonopy.to_phonopy_yaml",
    "فونون_ابي_فونوبي_فونوبي_اكتب_إجمالي_دوس": "phonopy.api_phonopy.Phonopy.write_total_dos",
    "فونون_ابي_فونوبي_فونوبي_اكتب_انيماتيون": "phonopy.api_phonopy.Phonopy.write_animation",
    "فونون_ابي_فونوبي_فونوبي_اكتب_بروجيكتيد_دوس": "phonopy.api_phonopy.Phonopy.write_projected_dos",
    "فونون_ابي_فونوبي_فونوبي_اكتب_ثيرمال_ديسبلاسيمينت_ماتريكس_إلى_سيف": "phonopy.api_phonopy.Phonopy.write_thermal_displacement_matrix_to_cif",
    "فونون_ابي_فونوبي_فونوبي_اكتب_مودولاتيونس": "phonopy.api_phonopy.Phonopy.write_modulations",
    "فونون_ابي_فونوبي_فونوبي_اكتب_هدف_5_باند_ستروكتور": "phonopy.api_phonopy.Phonopy.write_hdf5_band_structure",
    "فونون_ابي_فونوبي_فونوبي_اكتب_هدف_5_قبوينتس_فونون": "phonopy.api_phonopy.Phonopy.write_hdf5_qpoints_phonon",
    "فونون_ابي_فونوبي_فونوبي_اكتب_هدف_5_ميش": "phonopy.api_phonopy.Phonopy.write_hdf5_mesh",
    "فونون_ابي_فونوبي_فونوبي_اكتب_يامل_باند_ستروكتور": "phonopy.api_phonopy.Phonopy.write_yaml_band_structure",
    "فونون_ابي_فونوبي_فونوبي_اكتب_يامل_ثيرمال_بروبيرتيس": "phonopy.api_phonopy.Phonopy.write_yaml_thermal_properties",
    "فونون_ابي_فونوبي_فونوبي_اكتب_يامل_ثيرمال_ديسبلاسيمينت_ماتريسيس": "phonopy.api_phonopy.Phonopy.write_yaml_thermal_displacement_matrices",
    "فونون_ابي_فونوبي_فونوبي_اكتب_يامل_ثيرمال_ديسبلاسيمينتس": "phonopy.api_phonopy.Phonopy.write_yaml_thermal_displacements",
    "فونون_ابي_فونوبي_فونوبي_اكتب_يامل_قبوينتس_فونون": "phonopy.api_phonopy.Phonopy.write_yaml_qpoints_phonon",
    "فونون_ابي_فونوبي_فونوبي_اكتب_يامل_مودولاتيونس": "phonopy.api_phonopy.Phonopy.write_yaml_modulations",
    "فونون_ابي_فونوبي_فونوبي_اكتب_يامل_ميش": "phonopy.api_phonopy.Phonopy.write_yaml_mesh",
    "فونون_ابي_فونوبي_فونوبي_اكتب_يامل_يريبس": "phonopy.api_phonopy.Phonopy.write_yaml_irreps",
    "فونون_ابي_فونوبي_فونوبي_انسخ": "phonopy.api_phonopy.Phonopy.copy",
    "فونون_ابي_فونوبي_فونوبي_اوتو_إجمالي_دوس": "phonopy.api_phonopy.Phonopy.auto_total_dos",
    "فونون_ابي_فونوبي_فونوبي_اوتو_باند_ستروكتور": "phonopy.api_phonopy.Phonopy.auto_band_structure",
    "فونون_ابي_فونوبي_فونوبي_اوتو_بروجيكتيد_دوس": "phonopy.api_phonopy.Phonopy.auto_projected_dos",
    "فونون_ابي_فونوبي_فونوبي_برودوك_فورك_كونستانتس": "phonopy.api_phonopy.Phonopy.produce_force_constants",
    "فونون_ابي_فونوبي_فونوبي_بلوت_إجمالي_دوس": "phonopy.api_phonopy.Phonopy.plot_total_dos",
    "فونون_ابي_فونوبي_فونوبي_بلوت_باند_ستروكتور": "phonopy.api_phonopy.Phonopy.plot_band_structure",
    "فونون_ابي_فونوبي_فونوبي_بلوت_باند_ستروكتور_اند_دوس": "phonopy.api_phonopy.Phonopy.plot_band_structure_and_dos",
    "فونون_ابي_فونوبي_فونوبي_بلوت_بروجيكتيد_دوس": "phonopy.api_phonopy.Phonopy.plot_projected_dos",
    "فونون_ابي_فونوبي_فونوبي_بلوت_ثيرمال_بروبيرتيس": "phonopy.api_phonopy.Phonopy.plot_thermal_properties",
    "فونون_ابي_فونوبي_فونوبي_بلوت_ثيرمال_ديسبلاسيمينتس": "phonopy.api_phonopy.Phonopy.plot_thermal_displacements",
    "فونون_ابي_فونوبي_فونوبي_جلب_إجمالي_دوس_قاموس": "phonopy.api_phonopy.Phonopy.get_total_dos_dict",
    "فونون_ابي_فونوبي_فونوبي_جلب_باند_ستروكتور_قاموس": "phonopy.api_phonopy.Phonopy.get_band_structure_dict",
    "فونون_ابي_فونوبي_فونوبي_جلب_بروجيكتيد_دوس_قاموس": "phonopy.api_phonopy.Phonopy.get_projected_dos_dict",
    "فونون_ابي_فونوبي_فونوبي_جلب_ثيرمال_بروبيرتيس_قاموس": "phonopy.api_phonopy.Phonopy.get_thermal_properties_dict",
    "فونون_ابي_فونوبي_فونوبي_جلب_ثيرمال_ديسبلاسيمينت_ماتريسيس_قاموس": "phonopy.api_phonopy.Phonopy.get_thermal_displacement_matrices_dict",
    "فونون_ابي_فونوبي_فونوبي_جلب_ثيرمال_ديسبلاسيمينتس_قاموس": "phonopy.api_phonopy.Phonopy.get_thermal_displacements_dict",
    "فونون_ابي_فونوبي_فونوبي_جلب_جمّع_فيلوسيتي_عند_ق": "phonopy.api_phonopy.Phonopy.get_group_velocity_at_q",
    "فونون_ابي_فونوبي_فونوبي_جلب_ديبي_فريكوينسي": "phonopy.api_phonopy.Phonopy.get_Debye_frequency",
    "فونون_ابي_فونوبي_فونوبي_جلب_ديناميك_ستروكتور_عامل": "phonopy.api_phonopy.Phonopy.get_dynamic_structure_factor",
    "فونون_ابي_فونوبي_فونوبي_جلب_ديناميكال_ماتريكس_عند_ق": "phonopy.api_phonopy.Phonopy.get_dynamical_matrix_at_q",
    "فونون_ابي_فونوبي_فونوبي_جلب_عشوائي_ديسبلاسيمينتس_عند_تيمبيراتور": "phonopy.api_phonopy.Phonopy.get_random_displacements_at_temperature",
    "فونون_ابي_فونوبي_فونوبي_جلب_فريكوينسيس": "phonopy.api_phonopy.Phonopy.get_frequencies",
    "فونون_ابي_فونوبي_فونوبي_جلب_فريكوينسيس_ويث_يجينفيكتورس": "phonopy.api_phonopy.Phonopy.get_frequencies_with_eigenvectors",
    "فونون_ابي_فونوبي_فونوبي_جلب_قبوينتس_قاموس": "phonopy.api_phonopy.Phonopy.get_qpoints_dict",
    "فونون_ابي_فونوبي_فونوبي_جلب_مودولاتيد_سوبيرسيلس": "phonopy.api_phonopy.Phonopy.get_modulated_supercells",
    "فونون_ابي_فونوبي_فونوبي_جلب_مودولاتيونس_اند_سوبيرسيل": "phonopy.api_phonopy.Phonopy.get_modulations_and_supercell",
    "فونون_ابي_فونوبي_فونوبي_جلب_مومينت": "phonopy.api_phonopy.Phonopy.get_moment",
    "فونون_ابي_فونوبي_فونوبي_جلب_ميش_قاموس": "phonopy.api_phonopy.Phonopy.get_mesh_dict",
    "فونون_ابي_فونوبي_فونوبي_جينيرات_ديسبلاسيمينتس": "phonopy.api_phonopy.Phonopy.generate_displacements",
    "فونون_ابي_فونوبي_فونوبي_حمّل_ملب": "phonopy.api_phonopy.Phonopy.load_mlp",
    "فونون_ابي_فونوبي_فونوبي_ديفيلوب_ملب": "phonopy.api_phonopy.Phonopy.develop_mlp",
    "فونون_ابي_فونوبي_فونوبي_ريبليكات": "phonopy.api_phonopy.Phonopy.replicate",
    "فونون_ابي_فونوبي_فونوبي_ساف": "phonopy.api_phonopy.Phonopy.save",
    "فونون_ابي_فونوبي_فونوبي_ساف_ملب": "phonopy.api_phonopy.Phonopy.save_mlp",
    "فونون_ابي_فونوبي_فونوبي_سيميتريز_فورك_كونستانتس": "phonopy.api_phonopy.Phonopy.symmetrize_force_constants",
    "فونون_ابي_فونوبي_فونوبي_سيميتريز_فورك_كونستانتس_حسب_سباك_جمّع": "phonopy.api_phonopy.Phonopy.symmetrize_force_constants_by_space_group",
    "فونون_ابي_فونوبي_فونوبي_شغّل_إجمالي_دوس": "phonopy.api_phonopy.Phonopy.run_total_dos",
    "فونون_ابي_فونوبي_فونوبي_شغّل_باند_ستروكتور": "phonopy.api_phonopy.Phonopy.run_band_structure",
    "فونون_ابي_فونوبي_فونوبي_شغّل_بروجيكتيد_دوس": "phonopy.api_phonopy.Phonopy.run_projected_dos",
    "فونون_ابي_فونوبي_فونوبي_شغّل_ثيرمال_بروبيرتيس": "phonopy.api_phonopy.Phonopy.run_thermal_properties",
    "فونون_ابي_فونوبي_فونوبي_شغّل_ثيرمال_ديسبلاسيمينت_ماتريسيس": "phonopy.api_phonopy.Phonopy.run_thermal_displacement_matrices",
    "فونون_ابي_فونوبي_فونوبي_شغّل_ثيرمال_ديسبلاسيمينتس": "phonopy.api_phonopy.Phonopy.run_thermal_displacements",
    "فونون_ابي_فونوبي_فونوبي_شغّل_ديناميك_ستروكتور_عامل": "phonopy.api_phonopy.Phonopy.run_dynamic_structure_factor",
    "فونون_ابي_فونوبي_فونوبي_شغّل_قبوينتس": "phonopy.api_phonopy.Phonopy.run_qpoints",
    "فونون_ابي_فونوبي_فونوبي_شغّل_مودولاتيونس": "phonopy.api_phonopy.Phonopy.run_modulations",
    "فونون_ابي_فونوبي_فونوبي_شغّل_مومينت": "phonopy.api_phonopy.Phonopy.run_moment",
    "فونون_ابي_فونوبي_فونوبي_شغّل_ميش": "phonopy.api_phonopy.Phonopy.run_mesh",
    "فونون_ابي_فونوبي_فونوبي_شغّل_يريبس": "phonopy.api_phonopy.Phonopy.run_irreps",
    "فونون_ابي_فونوبي_فونوبي_شو_يريبس": "phonopy.api_phonopy.Phonopy.show_irreps",
    "فونون_ابي_فونوبي_فونوبي_ضبط_ديبي_فريكوينسي": "phonopy.api_phonopy.Phonopy.set_Debye_frequency",
    "فونون_ابي_فونوبي_فونوبي_ضبط_فورك_كونستانتس_زيرو_ويث_راديوس": "phonopy.api_phonopy.Phonopy.set_force_constants_zero_with_radius",
    "فونون_ابي_فونوبي_فونوبي_ضبط_يريبس": "phonopy.api_phonopy.Phonopy.set_irreps",
    "فونون_ابي_فونوبي_فونوبي_ف_2_ف": "phonopy.api_phonopy.Phonopy.ph2ph",
    "فونون_ابي_فونوبي_فونوبي_يفالوات_ملب": "phonopy.api_phonopy.Phonopy.evaluate_mlp",
    "فونون_ابي_فونوبي_فونوبي_ينيت_ديناميك_ستروكتور_عامل": "phonopy.api_phonopy.Phonopy.init_dynamic_structure_factor",
    "فونون_ابي_فونوبي_فونوبي_ينيت_عشوائي_ديسبلاسيمينتس": "phonopy.api_phonopy.Phonopy.init_random_displacements",
    "فونون_ابي_فونوبي_فونوبي_ينيت_ميش": "phonopy.api_phonopy.Phonopy.init_mesh",
    "فونون_ابي_قها_فونوبي_QHA": "phonopy.api_qha.PhonopyQHA",
    "فونون_ابي_قها_فونوبي_QHA_اكتب_بولك_مودولوس_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.write_bulk_modulus_temperature",
    "فونون_ابي_قها_فونوبي_QHA_اكتب_ثيرمال_يكسبانسيون": "phonopy.api_qha.PhonopyQHA.write_thermal_expansion",
    "فونون_ابي_قها_فونوبي_QHA_اكتب_جرونيسين_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.write_gruneisen_temperature",
    "فونون_ابي_قها_فونوبي_QHA_اكتب_جيبس_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.write_gibbs_temperature",
    "فونون_ابي_قها_فونوبي_QHA_اكتب_فولوم_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.write_volume_temperature",
    "فونون_ابي_قها_فونوبي_QHA_اكتب_هيت_كاباسيتي_P_بوليفيت": "phonopy.api_qha.PhonopyQHA.write_heat_capacity_P_polyfit",
    "فونون_ابي_قها_فونوبي_QHA_اكتب_هيت_كاباسيتي_P_نوميريكال": "phonopy.api_qha.PhonopyQHA.write_heat_capacity_P_numerical",
    "فونون_ابي_قها_فونوبي_QHA_اكتب_هيلمهولتز_فولوم": "phonopy.api_qha.PhonopyQHA.write_helmholtz_volume",
    "فونون_ابي_قها_فونوبي_QHA_اكتب_هيلمهولتز_فولوم_فيتيد": "phonopy.api_qha.PhonopyQHA.write_helmholtz_volume_fitted",
    "فونون_ابي_قها_فونوبي_QHA_اكتب_ينتروبي_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.write_entropy_temperature",
    "فونون_ابي_قها_فونوبي_QHA_اكتب_ينثالبي_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.write_enthalpy_temperature",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_بولك_مودولوس_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.plot_pdf_bulk_modulus_temperature",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_ثيرمال_يكسبانسيون": "phonopy.api_qha.PhonopyQHA.plot_pdf_thermal_expansion",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_جرونيسين_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.plot_pdf_gruneisen_temperature",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_جيبس_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.plot_pdf_gibbs_temperature",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_فولوم_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.plot_pdf_volume_temperature",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_هيت_كاباسيتي_P_بوليفيت": "phonopy.api_qha.PhonopyQHA.plot_pdf_heat_capacity_P_polyfit",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_هيت_كاباسيتي_P_نوميريكال": "phonopy.api_qha.PhonopyQHA.plot_pdf_heat_capacity_P_numerical",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_هيلمهولتز_فولوم": "phonopy.api_qha.PhonopyQHA.plot_pdf_helmholtz_volume",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_بولك_مودولوس": "phonopy.api_qha.PhonopyQHA.plot_bulk_modulus",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_بولك_مودولوس_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.plot_bulk_modulus_temperature",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_ثيرمال_يكسبانسيون": "phonopy.api_qha.PhonopyQHA.plot_thermal_expansion",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_جرونيسين_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.plot_gruneisen_temperature",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_جيبس_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.plot_gibbs_temperature",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_فولوم_تيمبيراتور": "phonopy.api_qha.PhonopyQHA.plot_volume_temperature",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_قها": "phonopy.api_qha.PhonopyQHA.plot_qha",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_هيت_كاباسيتي_P_بوليفيت": "phonopy.api_qha.PhonopyQHA.plot_heat_capacity_P_polyfit",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_هيت_كاباسيتي_P_نوميريكال": "phonopy.api_qha.PhonopyQHA.plot_heat_capacity_P_numerical",
    "فونون_ابي_قها_فونوبي_QHA_بلوت_هيلمهولتز_فولوم": "phonopy.api_qha.PhonopyQHA.plot_helmholtz_volume",
    "فونون_ابي_قها_فونوبي_QHA_جلب_بولك_مودولوس_باراميتيرس": "phonopy.api_qha.PhonopyQHA.get_bulk_modulus_parameters",
    "فونون_استثناء_BORN_ملف_بارس_خطأ": "phonopy.exception.BORNFileParseError",
    "فونون_استثناء_بيبوليملب_ترينينج_داتاسيت_نوت_فاوند_خطأ": "phonopy.exception.PypolymlpTrainingDatasetNotFoundError",
    "فونون_استثناء_بيبوليملب_ديفيلوبمينت_خطأ": "phonopy.exception.PypolymlpDevelopmentError",
    "فونون_استثناء_بيبوليملب_ريلاكساتيون_خطأ": "phonopy.exception.PypolymlpRelaxationError",
    "فونون_استثناء_بيبوليملب_فيرسيون_خطأ": "phonopy.exception.PypolymlpVersionError",
    "فونون_استثناء_بيبوليملب_ملف_نوت_فاوند_خطأ": "phonopy.exception.PypolymlpFileNotFoundError",
    "فونون_استثناء_سيل_نوت_فاوند_خطأ": "phonopy.exception.CellNotFoundError",
    "فونون_استثناء_فورسيسيتس_نوت_فاوند_خطأ": "phonopy.exception.ForcesetsNotFoundError",
    "فونون_استثناء_فورك_كالكولاتور_ريكويريد_خطأ": "phonopy.exception.ForceCalculatorRequiredError",
    "فونون_استثناء_فورك_كونستانتس_كالكولاتور_نوت_فاوند_خطأ": "phonopy.exception.ForceConstantsCalculatorNotFoundError",
    "فونون_استثناء_ماجموم_قيمة_خطأ": "phonopy.exception.MagmomValueError",
    "فونون_استثناء_نوت_فونوبي_يامل_خطأ": "phonopy.exception.NotPhonopyYamlError",
    "فونون_فيسيكال_ونيتس_جلب_فيسيكال_ونيتس": "phonopy.physical_units.get_physical_units",
    "فونون_فيسيكال_ونيتس_جلب_كالكولاتور_فيسيكال_ونيتس": "phonopy.physical_units.get_calculator_physical_units",
    "فونون_فيسيكال_ونيتس_ضبط_فيسيكال_ونيتس": "phonopy.physical_units.set_physical_units",
    "فونون_فيسيكال_ونيتس_فيسيكال_ونيتس": "phonopy.physical_units.PhysicalUnits",
    "فونون_فيسيكال_ونيتس_فيسيكال_ونيتس_جينيراتور": "phonopy.physical_units.PhysicalUnitsGenerator",
    "فونون_فيسيكال_ونيتس_كالكولاتور_فيسيكال_ونيتس": "phonopy.physical_units.CalculatorPhysicalUnits",
    "فونون_فيسيكال_ونيتس_كالكولاتور_فيسيكال_ونيتس_جلب": "phonopy.physical_units.CalculatorPhysicalUnits.get",
    "فونون_فيسيكال_ونيتس_كالكولاتور_فيسيكال_ونيتس_عناصر": "phonopy.physical_units.CalculatorPhysicalUnits.items",
    "فونون_فيسيكال_ونيتس_كالكولاتور_فيسيكال_ونيتس_فيلد_ناميس": "phonopy.physical_units.CalculatorPhysicalUnits.field_names",
    "فونون_فيسيكال_ونيتس_كالكولاتور_فيسيكال_ونيتس_قيم": "phonopy.physical_units.CalculatorPhysicalUnits.values",
    "فونون_فيسيكال_ونيتس_كالكولاتور_فيسيكال_ونيتس_مفاتيح": "phonopy.physical_units.CalculatorPhysicalUnits.keys",
    "فونون_ملف_IO_اقرأ_ثيرمال_بروبيرتيس_يامل": "phonopy.file_IO.read_thermal_properties_yaml",
    "فونون_ملف_IO_اقرأ_ف_ي": "phonopy.file_IO.read_v_e",
    "فونون_ملف_IO_اقرأ_فورك_كونستانتس_هدف_5": "phonopy.file_IO.read_force_constants_hdf5",
    "فونون_ملف_IO_اقرأ_يف": "phonopy.file_IO.read_efe",
    "فونون_ملف_IO_اكتب_BORN": "phonopy.file_IO.write_BORN",
    "فونون_ملف_IO_اكتب_FORCE_SETS": "phonopy.file_IO.write_FORCE_SETS",
    "فونون_ملف_IO_اكتب_FORCE_كونستانتس": "phonopy.file_IO.write_FORCE_CONSTANTS",
    "فونون_ملف_IO_اكتب_ديسب_يامل": "phonopy.file_IO.write_disp_yaml",
    "فونون_ملف_IO_اكتب_ديسب_يامل_فروم_داتاسيت": "phonopy.file_IO.write_disp_yaml_from_dataset",
    "فونون_ملف_IO_اكتب_فورك_كونستانتس_إلى_هدف_5": "phonopy.file_IO.write_force_constants_to_hdf5",
    "فونون_ملف_IO_بارس_BORN": "phonopy.file_IO.parse_BORN",
    "فونون_ملف_IO_بارس_BORN_فروم_سترينجس": "phonopy.file_IO.parse_BORN_from_strings",
    "فونون_ملف_IO_بارس_DISP": "phonopy.file_IO.parse_DISP",
    "فونون_ملف_IO_بارس_FORCE_SETS": "phonopy.file_IO.parse_FORCE_SETS",
    "فونون_ملف_IO_بارس_FORCE_SETS_فروم_سترينجس": "phonopy.file_IO.parse_FORCE_SETS_from_strings",
    "فونون_ملف_IO_بارس_FORCE_كونستانتس": "phonopy.file_IO.parse_FORCE_CONSTANTS",
    "فونون_ملف_IO_بارس_ديسب_يامل": "phonopy.file_IO.parse_disp_yaml",
    "فونون_ملف_IO_بارس_قبوينتس": "phonopy.file_IO.parse_QPOINTS",
    "فونون_ملف_IO_تشيك_فورك_كونستانتس_ينديسيس": "phonopy.file_IO.check_force_constants_indices",
    "فونون_ملف_IO_تكرار_كوليكت_فورسيس": "phonopy.file_IO.iter_collect_forces",
    "فونون_ملف_IO_جلب_BORN_أسطر": "phonopy.file_IO.get_BORN_lines",
    "فونون_ملف_IO_جلب_FORCE_SETS_أسطر": "phonopy.file_IO.get_FORCE_SETS_lines",
    "فونون_ملف_IO_جلب_FORCE_SETS_نوع": "phonopy.file_IO.get_FORCE_SETS_type",
    "فونون_ملف_IO_جلب_FORCE_كونستانتس_أسطر": "phonopy.file_IO.get_FORCE_CONSTANTS_lines",
    "فونون_ملف_IO_جلب_بورن_باراميتيرس": "phonopy.file_IO.get_born_parameters",
    "فونون_ملف_IO_جلب_داتاسيت_نوع_2": "phonopy.file_IO.get_dataset_type2",
    "فونون_ملف_IO_جلب_سوبورتيد_ملف_يكستينسيونس_فور_كومبريسيون": "phonopy.file_IO.get_supported_file_extensions_for_compression",
    "فونون_ملف_IO_جلب_سيل_فروم_ديسب_يامل": "phonopy.file_IO.get_cell_from_disp_yaml",
    "فونون_ملف_IO_جلب_يو_مودول_إلى_ديكومبريس": "phonopy.file_IO.get_io_module_to_decompress",
    "فونون_ملف_IO_كوليكت_فورسيس": "phonopy.file_IO.collect_forces",
    "فونون_ملف_IO_يس_ملف_فونوبي_يامل": "phonopy.file_IO.is_file_phonopy_yaml",
    "فونون_وتيلس_جلب_دوت_اكسيس_داتاسيت": "phonopy.utils.get_dot_access_dataset",
    "فونون_وتيلس_سيميلاريتي_ترانسفورماتيون": "phonopy.utils.similarity_transformation",
}

PHONOPY_CONSTS = {
    "فونون_ونيتس_AMU": "phonopy.units.AMU",
    "فونون_ونيتس_EV": "phonopy.units.EV",
}

IMPORT_MODULES = ['phonopy', 'phonopy.api_gruneisen', 'phonopy.api_phonopy', 'phonopy.api_qha', 'phonopy.exception', 'phonopy.file_IO', 'phonopy.physical_units', 'phonopy.units', 'phonopy.utils']
IMPORT_CHECK = r"(?<![\w.])(?:phonopy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PHONOPY_HELP = [
    "# phonopy - حسابات الفونونات",
]

_PHONOPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _phonopy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PHONOPY_CONSTS:
        return PHONOPY_CONSTS[word]
    if word in PHONOPY_FUNCS:
        return PHONOPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PHONOPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PHONOPY_TOKEN.sub(_phonopy_replace, text)
