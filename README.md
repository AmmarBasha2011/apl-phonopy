Last updated: 2026-12-02

# مكتبة phonopy للغة APL

حسابات الفونونات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `phonopy`.

## التثبيت

```
عمار مكتبة تحميل phonopy
```

أو من داخل مشروعك:

```apl
استورد phonopy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `phonopy`، فلازم تكون متسطبة:

```
pip install phonopy
```

## الكلمات اللي بتضيفها

**177 عنصراً عربياً** (الدوال: 175، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فونون_ابي_جرونيسين_فونوبي_جرونيسين` | `phonopy.api_gruneisen.PhonopyGruneisen` | دالة |
| `فونون_ابي_جرونيسين_فونوبي_جرونيسين_اكتب_هدف_5_ميش` | `phonopy.api_gruneisen.PhonopyGruneisen.write_hdf5_mesh` | دالة |
| `فونون_ابي_جرونيسين_فونوبي_جرونيسين_اكتب_يامل_باند_ستروكتور` | `phonopy.api_gruneisen.PhonopyGruneisen.write_yaml_band_structure` | دالة |
| `فونون_ابي_جرونيسين_فونوبي_جرونيسين_اكتب_يامل_ميش` | `phonopy.api_gruneisen.PhonopyGruneisen.write_yaml_mesh` | دالة |
| `فونون_ابي_جرونيسين_فونوبي_جرونيسين_بلوت_باند_ستروكتور` | `phonopy.api_gruneisen.PhonopyGruneisen.plot_band_structure` | دالة |
| `فونون_ابي_جرونيسين_فونوبي_جرونيسين_بلوت_ميش` | `phonopy.api_gruneisen.PhonopyGruneisen.plot_mesh` | دالة |
| `فونون_ابي_جرونيسين_فونوبي_جرونيسين_جلب_باند_ستروكتور` | `phonopy.api_gruneisen.PhonopyGruneisen.get_band_structure` | دالة |
| `فونون_ابي_جرونيسين_فونوبي_جرونيسين_جلب_فونون` | `phonopy.api_gruneisen.PhonopyGruneisen.get_phonon` | دالة |
| `فونون_ابي_جرونيسين_فونوبي_جرونيسين_جلب_ميش` | `phonopy.api_gruneisen.PhonopyGruneisen.get_mesh` | دالة |
| `فونون_ابي_جرونيسين_فونوبي_جرونيسين_ضبط_باند_ستروكتور` | `phonopy.api_gruneisen.PhonopyGruneisen.set_band_structure` | دالة |
| `فونون_ابي_جرونيسين_فونوبي_جرونيسين_ضبط_ميش` | `phonopy.api_gruneisen.PhonopyGruneisen.set_mesh` | دالة |
| `فونون_ابي_فونوبي_ضبط_بيانات_إلى_فونوبي_يامل` | `phonopy.api_phonopy.set_data_to_phonopy_yaml` | دالة |
| `فونون_ابي_فونوبي_فونوبي` | `phonopy.api_phonopy.Phonopy` | دالة |
| `فونون_ابي_فونوبي_فونوبي_إلى_فونوبي_يامل` | `phonopy.api_phonopy.Phonopy.to_phonopy_yaml` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_إجمالي_دوس` | `phonopy.api_phonopy.Phonopy.write_total_dos` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_انيماتيون` | `phonopy.api_phonopy.Phonopy.write_animation` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_بروجيكتيد_دوس` | `phonopy.api_phonopy.Phonopy.write_projected_dos` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_ثيرمال_ديسبلاسيمينت_ماتريكس_إلى_سيف` | `phonopy.api_phonopy.Phonopy.write_thermal_displacement_matrix_to_cif` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_مودولاتيونس` | `phonopy.api_phonopy.Phonopy.write_modulations` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_هدف_5_باند_ستروكتور` | `phonopy.api_phonopy.Phonopy.write_hdf5_band_structure` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_هدف_5_قبوينتس_فونون` | `phonopy.api_phonopy.Phonopy.write_hdf5_qpoints_phonon` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_هدف_5_ميش` | `phonopy.api_phonopy.Phonopy.write_hdf5_mesh` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_يامل_باند_ستروكتور` | `phonopy.api_phonopy.Phonopy.write_yaml_band_structure` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_يامل_ثيرمال_بروبيرتيس` | `phonopy.api_phonopy.Phonopy.write_yaml_thermal_properties` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_يامل_ثيرمال_ديسبلاسيمينت_ماتريسيس` | `phonopy.api_phonopy.Phonopy.write_yaml_thermal_displacement_matrices` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_يامل_ثيرمال_ديسبلاسيمينتس` | `phonopy.api_phonopy.Phonopy.write_yaml_thermal_displacements` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_يامل_قبوينتس_فونون` | `phonopy.api_phonopy.Phonopy.write_yaml_qpoints_phonon` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_يامل_مودولاتيونس` | `phonopy.api_phonopy.Phonopy.write_yaml_modulations` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_يامل_ميش` | `phonopy.api_phonopy.Phonopy.write_yaml_mesh` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اكتب_يامل_يريبس` | `phonopy.api_phonopy.Phonopy.write_yaml_irreps` | دالة |
| `فونون_ابي_فونوبي_فونوبي_انسخ` | `phonopy.api_phonopy.Phonopy.copy` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اوتو_إجمالي_دوس` | `phonopy.api_phonopy.Phonopy.auto_total_dos` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اوتو_باند_ستروكتور` | `phonopy.api_phonopy.Phonopy.auto_band_structure` | دالة |
| `فونون_ابي_فونوبي_فونوبي_اوتو_بروجيكتيد_دوس` | `phonopy.api_phonopy.Phonopy.auto_projected_dos` | دالة |
| `فونون_ابي_فونوبي_فونوبي_برودوك_فورك_كونستانتس` | `phonopy.api_phonopy.Phonopy.produce_force_constants` | دالة |
| `فونون_ابي_فونوبي_فونوبي_بلوت_إجمالي_دوس` | `phonopy.api_phonopy.Phonopy.plot_total_dos` | دالة |
| `فونون_ابي_فونوبي_فونوبي_بلوت_باند_ستروكتور` | `phonopy.api_phonopy.Phonopy.plot_band_structure` | دالة |
| `فونون_ابي_فونوبي_فونوبي_بلوت_باند_ستروكتور_اند_دوس` | `phonopy.api_phonopy.Phonopy.plot_band_structure_and_dos` | دالة |
| `فونون_ابي_فونوبي_فونوبي_بلوت_بروجيكتيد_دوس` | `phonopy.api_phonopy.Phonopy.plot_projected_dos` | دالة |
| `فونون_ابي_فونوبي_فونوبي_بلوت_ثيرمال_بروبيرتيس` | `phonopy.api_phonopy.Phonopy.plot_thermal_properties` | دالة |
| `فونون_ابي_فونوبي_فونوبي_بلوت_ثيرمال_ديسبلاسيمينتس` | `phonopy.api_phonopy.Phonopy.plot_thermal_displacements` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_إجمالي_دوس_قاموس` | `phonopy.api_phonopy.Phonopy.get_total_dos_dict` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_باند_ستروكتور_قاموس` | `phonopy.api_phonopy.Phonopy.get_band_structure_dict` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_بروجيكتيد_دوس_قاموس` | `phonopy.api_phonopy.Phonopy.get_projected_dos_dict` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_ثيرمال_بروبيرتيس_قاموس` | `phonopy.api_phonopy.Phonopy.get_thermal_properties_dict` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_ثيرمال_ديسبلاسيمينت_ماتريسيس_قاموس` | `phonopy.api_phonopy.Phonopy.get_thermal_displacement_matrices_dict` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_ثيرمال_ديسبلاسيمينتس_قاموس` | `phonopy.api_phonopy.Phonopy.get_thermal_displacements_dict` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_جمّع_فيلوسيتي_عند_ق` | `phonopy.api_phonopy.Phonopy.get_group_velocity_at_q` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_ديبي_فريكوينسي` | `phonopy.api_phonopy.Phonopy.get_Debye_frequency` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_ديناميك_ستروكتور_عامل` | `phonopy.api_phonopy.Phonopy.get_dynamic_structure_factor` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_ديناميكال_ماتريكس_عند_ق` | `phonopy.api_phonopy.Phonopy.get_dynamical_matrix_at_q` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_عشوائي_ديسبلاسيمينتس_عند_تيمبيراتور` | `phonopy.api_phonopy.Phonopy.get_random_displacements_at_temperature` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_فريكوينسيس` | `phonopy.api_phonopy.Phonopy.get_frequencies` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_فريكوينسيس_ويث_يجينفيكتورس` | `phonopy.api_phonopy.Phonopy.get_frequencies_with_eigenvectors` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_قبوينتس_قاموس` | `phonopy.api_phonopy.Phonopy.get_qpoints_dict` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_مودولاتيد_سوبيرسيلس` | `phonopy.api_phonopy.Phonopy.get_modulated_supercells` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_مودولاتيونس_اند_سوبيرسيل` | `phonopy.api_phonopy.Phonopy.get_modulations_and_supercell` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_مومينت` | `phonopy.api_phonopy.Phonopy.get_moment` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جلب_ميش_قاموس` | `phonopy.api_phonopy.Phonopy.get_mesh_dict` | دالة |
| `فونون_ابي_فونوبي_فونوبي_جينيرات_ديسبلاسيمينتس` | `phonopy.api_phonopy.Phonopy.generate_displacements` | دالة |
| `فونون_ابي_فونوبي_فونوبي_حمّل_ملب` | `phonopy.api_phonopy.Phonopy.load_mlp` | دالة |
| `فونون_ابي_فونوبي_فونوبي_ديفيلوب_ملب` | `phonopy.api_phonopy.Phonopy.develop_mlp` | دالة |
| `فونون_ابي_فونوبي_فونوبي_ريبليكات` | `phonopy.api_phonopy.Phonopy.replicate` | دالة |
| `فونون_ابي_فونوبي_فونوبي_ساف` | `phonopy.api_phonopy.Phonopy.save` | دالة |
| `فونون_ابي_فونوبي_فونوبي_ساف_ملب` | `phonopy.api_phonopy.Phonopy.save_mlp` | دالة |
| `فونون_ابي_فونوبي_فونوبي_سيميتريز_فورك_كونستانتس` | `phonopy.api_phonopy.Phonopy.symmetrize_force_constants` | دالة |
| `فونون_ابي_فونوبي_فونوبي_سيميتريز_فورك_كونستانتس_حسب_سباك_جمّع` | `phonopy.api_phonopy.Phonopy.symmetrize_force_constants_by_space_group` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شغّل_إجمالي_دوس` | `phonopy.api_phonopy.Phonopy.run_total_dos` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شغّل_باند_ستروكتور` | `phonopy.api_phonopy.Phonopy.run_band_structure` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شغّل_بروجيكتيد_دوس` | `phonopy.api_phonopy.Phonopy.run_projected_dos` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شغّل_ثيرمال_بروبيرتيس` | `phonopy.api_phonopy.Phonopy.run_thermal_properties` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شغّل_ثيرمال_ديسبلاسيمينت_ماتريسيس` | `phonopy.api_phonopy.Phonopy.run_thermal_displacement_matrices` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شغّل_ثيرمال_ديسبلاسيمينتس` | `phonopy.api_phonopy.Phonopy.run_thermal_displacements` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شغّل_ديناميك_ستروكتور_عامل` | `phonopy.api_phonopy.Phonopy.run_dynamic_structure_factor` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شغّل_قبوينتس` | `phonopy.api_phonopy.Phonopy.run_qpoints` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شغّل_مودولاتيونس` | `phonopy.api_phonopy.Phonopy.run_modulations` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شغّل_مومينت` | `phonopy.api_phonopy.Phonopy.run_moment` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شغّل_ميش` | `phonopy.api_phonopy.Phonopy.run_mesh` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شغّل_يريبس` | `phonopy.api_phonopy.Phonopy.run_irreps` | دالة |
| `فونون_ابي_فونوبي_فونوبي_شو_يريبس` | `phonopy.api_phonopy.Phonopy.show_irreps` | دالة |
| `فونون_ابي_فونوبي_فونوبي_ضبط_ديبي_فريكوينسي` | `phonopy.api_phonopy.Phonopy.set_Debye_frequency` | دالة |
| `فونون_ابي_فونوبي_فونوبي_ضبط_فورك_كونستانتس_زيرو_ويث_راديوس` | `phonopy.api_phonopy.Phonopy.set_force_constants_zero_with_radius` | دالة |
| `فونون_ابي_فونوبي_فونوبي_ضبط_يريبس` | `phonopy.api_phonopy.Phonopy.set_irreps` | دالة |
| `فونون_ابي_فونوبي_فونوبي_ف_2_ف` | `phonopy.api_phonopy.Phonopy.ph2ph` | دالة |
| `فونون_ابي_فونوبي_فونوبي_يفالوات_ملب` | `phonopy.api_phonopy.Phonopy.evaluate_mlp` | دالة |
| `فونون_ابي_فونوبي_فونوبي_ينيت_ديناميك_ستروكتور_عامل` | `phonopy.api_phonopy.Phonopy.init_dynamic_structure_factor` | دالة |
| `فونون_ابي_فونوبي_فونوبي_ينيت_عشوائي_ديسبلاسيمينتس` | `phonopy.api_phonopy.Phonopy.init_random_displacements` | دالة |
| `فونون_ابي_فونوبي_فونوبي_ينيت_ميش` | `phonopy.api_phonopy.Phonopy.init_mesh` | دالة |
| `فونون_ابي_قها_فونوبي_QHA` | `phonopy.api_qha.PhonopyQHA` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_اكتب_بولك_مودولوس_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.write_bulk_modulus_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_اكتب_ثيرمال_يكسبانسيون` | `phonopy.api_qha.PhonopyQHA.write_thermal_expansion` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_اكتب_جرونيسين_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.write_gruneisen_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_اكتب_جيبس_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.write_gibbs_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_اكتب_فولوم_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.write_volume_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_اكتب_هيت_كاباسيتي_P_بوليفيت` | `phonopy.api_qha.PhonopyQHA.write_heat_capacity_P_polyfit` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_اكتب_هيت_كاباسيتي_P_نوميريكال` | `phonopy.api_qha.PhonopyQHA.write_heat_capacity_P_numerical` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_اكتب_هيلمهولتز_فولوم` | `phonopy.api_qha.PhonopyQHA.write_helmholtz_volume` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_اكتب_هيلمهولتز_فولوم_فيتيد` | `phonopy.api_qha.PhonopyQHA.write_helmholtz_volume_fitted` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_اكتب_ينتروبي_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.write_entropy_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_اكتب_ينثالبي_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.write_enthalpy_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_بولك_مودولوس_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.plot_pdf_bulk_modulus_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_ثيرمال_يكسبانسيون` | `phonopy.api_qha.PhonopyQHA.plot_pdf_thermal_expansion` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_جرونيسين_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.plot_pdf_gruneisen_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_جيبس_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.plot_pdf_gibbs_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_فولوم_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.plot_pdf_volume_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_هيت_كاباسيتي_P_بوليفيت` | `phonopy.api_qha.PhonopyQHA.plot_pdf_heat_capacity_P_polyfit` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_هيت_كاباسيتي_P_نوميريكال` | `phonopy.api_qha.PhonopyQHA.plot_pdf_heat_capacity_P_numerical` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_بدف_هيلمهولتز_فولوم` | `phonopy.api_qha.PhonopyQHA.plot_pdf_helmholtz_volume` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_بولك_مودولوس` | `phonopy.api_qha.PhonopyQHA.plot_bulk_modulus` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_بولك_مودولوس_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.plot_bulk_modulus_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_ثيرمال_يكسبانسيون` | `phonopy.api_qha.PhonopyQHA.plot_thermal_expansion` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_جرونيسين_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.plot_gruneisen_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_جيبس_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.plot_gibbs_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_فولوم_تيمبيراتور` | `phonopy.api_qha.PhonopyQHA.plot_volume_temperature` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_قها` | `phonopy.api_qha.PhonopyQHA.plot_qha` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_هيت_كاباسيتي_P_بوليفيت` | `phonopy.api_qha.PhonopyQHA.plot_heat_capacity_P_polyfit` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_هيت_كاباسيتي_P_نوميريكال` | `phonopy.api_qha.PhonopyQHA.plot_heat_capacity_P_numerical` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_بلوت_هيلمهولتز_فولوم` | `phonopy.api_qha.PhonopyQHA.plot_helmholtz_volume` | دالة |
| `فونون_ابي_قها_فونوبي_QHA_جلب_بولك_مودولوس_باراميتيرس` | `phonopy.api_qha.PhonopyQHA.get_bulk_modulus_parameters` | دالة |
| `فونون_استثناء_BORN_ملف_بارس_خطأ` | `phonopy.exception.BORNFileParseError` | دالة |
| `فونون_استثناء_بيبوليملب_ترينينج_داتاسيت_نوت_فاوند_خطأ` | `phonopy.exception.PypolymlpTrainingDatasetNotFoundError` | دالة |
| `فونون_استثناء_بيبوليملب_ديفيلوبمينت_خطأ` | `phonopy.exception.PypolymlpDevelopmentError` | دالة |
| `فونون_استثناء_بيبوليملب_ريلاكساتيون_خطأ` | `phonopy.exception.PypolymlpRelaxationError` | دالة |
| `فونون_استثناء_بيبوليملب_فيرسيون_خطأ` | `phonopy.exception.PypolymlpVersionError` | دالة |
| `فونون_استثناء_بيبوليملب_ملف_نوت_فاوند_خطأ` | `phonopy.exception.PypolymlpFileNotFoundError` | دالة |
| `فونون_استثناء_سيل_نوت_فاوند_خطأ` | `phonopy.exception.CellNotFoundError` | دالة |
| `فونون_استثناء_فورسيسيتس_نوت_فاوند_خطأ` | `phonopy.exception.ForcesetsNotFoundError` | دالة |
| `فونون_استثناء_فورك_كالكولاتور_ريكويريد_خطأ` | `phonopy.exception.ForceCalculatorRequiredError` | دالة |
| `فونون_استثناء_فورك_كونستانتس_كالكولاتور_نوت_فاوند_خطأ` | `phonopy.exception.ForceConstantsCalculatorNotFoundError` | دالة |
| `فونون_استثناء_ماجموم_قيمة_خطأ` | `phonopy.exception.MagmomValueError` | دالة |
| `فونون_استثناء_نوت_فونوبي_يامل_خطأ` | `phonopy.exception.NotPhonopyYamlError` | دالة |
| `فونون_فيسيكال_ونيتس_جلب_فيسيكال_ونيتس` | `phonopy.physical_units.get_physical_units` | دالة |
| `فونون_فيسيكال_ونيتس_جلب_كالكولاتور_فيسيكال_ونيتس` | `phonopy.physical_units.get_calculator_physical_units` | دالة |
| `فونون_فيسيكال_ونيتس_ضبط_فيسيكال_ونيتس` | `phonopy.physical_units.set_physical_units` | دالة |
| `فونون_فيسيكال_ونيتس_فيسيكال_ونيتس` | `phonopy.physical_units.PhysicalUnits` | دالة |
| `فونون_فيسيكال_ونيتس_فيسيكال_ونيتس_جينيراتور` | `phonopy.physical_units.PhysicalUnitsGenerator` | دالة |
| `فونون_فيسيكال_ونيتس_كالكولاتور_فيسيكال_ونيتس` | `phonopy.physical_units.CalculatorPhysicalUnits` | دالة |
| `فونون_فيسيكال_ونيتس_كالكولاتور_فيسيكال_ونيتس_جلب` | `phonopy.physical_units.CalculatorPhysicalUnits.get` | دالة |
| `فونون_فيسيكال_ونيتس_كالكولاتور_فيسيكال_ونيتس_عناصر` | `phonopy.physical_units.CalculatorPhysicalUnits.items` | دالة |
| `فونون_فيسيكال_ونيتس_كالكولاتور_فيسيكال_ونيتس_فيلد_ناميس` | `phonopy.physical_units.CalculatorPhysicalUnits.field_names` | دالة |
| `فونون_فيسيكال_ونيتس_كالكولاتور_فيسيكال_ونيتس_قيم` | `phonopy.physical_units.CalculatorPhysicalUnits.values` | دالة |
| `فونون_فيسيكال_ونيتس_كالكولاتور_فيسيكال_ونيتس_مفاتيح` | `phonopy.physical_units.CalculatorPhysicalUnits.keys` | دالة |
| `فونون_ملف_IO_اقرأ_ثيرمال_بروبيرتيس_يامل` | `phonopy.file_IO.read_thermal_properties_yaml` | دالة |
| `فونون_ملف_IO_اقرأ_ف_ي` | `phonopy.file_IO.read_v_e` | دالة |
| `فونون_ملف_IO_اقرأ_فورك_كونستانتس_هدف_5` | `phonopy.file_IO.read_force_constants_hdf5` | دالة |
| `فونون_ملف_IO_اقرأ_يف` | `phonopy.file_IO.read_efe` | دالة |
| `فونون_ملف_IO_اكتب_BORN` | `phonopy.file_IO.write_BORN` | دالة |
| `فونون_ملف_IO_اكتب_FORCE_SETS` | `phonopy.file_IO.write_FORCE_SETS` | دالة |
| `فونون_ملف_IO_اكتب_FORCE_كونستانتس` | `phonopy.file_IO.write_FORCE_CONSTANTS` | دالة |
| `فونون_ملف_IO_اكتب_ديسب_يامل` | `phonopy.file_IO.write_disp_yaml` | دالة |
| `فونون_ملف_IO_اكتب_ديسب_يامل_فروم_داتاسيت` | `phonopy.file_IO.write_disp_yaml_from_dataset` | دالة |
| `فونون_ملف_IO_اكتب_فورك_كونستانتس_إلى_هدف_5` | `phonopy.file_IO.write_force_constants_to_hdf5` | دالة |
| `فونون_ملف_IO_بارس_BORN` | `phonopy.file_IO.parse_BORN` | دالة |
| `فونون_ملف_IO_بارس_BORN_فروم_سترينجس` | `phonopy.file_IO.parse_BORN_from_strings` | دالة |
| `فونون_ملف_IO_بارس_DISP` | `phonopy.file_IO.parse_DISP` | دالة |
| `فونون_ملف_IO_بارس_FORCE_SETS` | `phonopy.file_IO.parse_FORCE_SETS` | دالة |
| `فونون_ملف_IO_بارس_FORCE_SETS_فروم_سترينجس` | `phonopy.file_IO.parse_FORCE_SETS_from_strings` | دالة |
| `فونون_ملف_IO_بارس_FORCE_كونستانتس` | `phonopy.file_IO.parse_FORCE_CONSTANTS` | دالة |
| `فونون_ملف_IO_بارس_ديسب_يامل` | `phonopy.file_IO.parse_disp_yaml` | دالة |
| `فونون_ملف_IO_بارس_قبوينتس` | `phonopy.file_IO.parse_QPOINTS` | دالة |
| `فونون_ملف_IO_تشيك_فورك_كونستانتس_ينديسيس` | `phonopy.file_IO.check_force_constants_indices` | دالة |
| `فونون_ملف_IO_تكرار_كوليكت_فورسيس` | `phonopy.file_IO.iter_collect_forces` | دالة |
| `فونون_ملف_IO_جلب_BORN_أسطر` | `phonopy.file_IO.get_BORN_lines` | دالة |
| `فونون_ملف_IO_جلب_FORCE_SETS_أسطر` | `phonopy.file_IO.get_FORCE_SETS_lines` | دالة |
| `فونون_ملف_IO_جلب_FORCE_SETS_نوع` | `phonopy.file_IO.get_FORCE_SETS_type` | دالة |
| `فونون_ملف_IO_جلب_FORCE_كونستانتس_أسطر` | `phonopy.file_IO.get_FORCE_CONSTANTS_lines` | دالة |
| `فونون_ملف_IO_جلب_بورن_باراميتيرس` | `phonopy.file_IO.get_born_parameters` | دالة |
| `فونون_ملف_IO_جلب_داتاسيت_نوع_2` | `phonopy.file_IO.get_dataset_type2` | دالة |
| `فونون_ملف_IO_جلب_سوبورتيد_ملف_يكستينسيونس_فور_كومبريسيون` | `phonopy.file_IO.get_supported_file_extensions_for_compression` | دالة |
| `فونون_ملف_IO_جلب_سيل_فروم_ديسب_يامل` | `phonopy.file_IO.get_cell_from_disp_yaml` | دالة |
| `فونون_ملف_IO_جلب_يو_مودول_إلى_ديكومبريس` | `phonopy.file_IO.get_io_module_to_decompress` | دالة |
| `فونون_ملف_IO_كوليكت_فورسيس` | `phonopy.file_IO.collect_forces` | دالة |
| `فونون_ملف_IO_يس_ملف_فونوبي_يامل` | `phonopy.file_IO.is_file_phonopy_yaml` | دالة |
| `فونون_وتيلس_جلب_دوت_اكسيس_داتاسيت` | `phonopy.utils.get_dot_access_dataset` | دالة |
| `فونون_وتيلس_سيميلاريتي_ترانسفورماتيون` | `phonopy.utils.similarity_transformation` | دالة |
| `فونون_ونيتس_AMU` | `phonopy.units.AMU` | ثابت |
| `فونون_ونيتس_EV` | `phonopy.units.EV` | ثابت |
