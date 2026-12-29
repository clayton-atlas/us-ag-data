# Tables

Every file in `tables/` is one table. Common columns: `state` (two letters), `county`, `county_fips` (five digits, as text), `source_name`, `source_url`, `last_seen` (date pulled) and `source_id` (the source's own key). Years, dates and `period` say what time a row covers.

## People and work

### aewr

299,335 rows. One row is one wage rate, area and period. Years 1994 to 2026.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `period`, `frequency`, `series`, `value`, `unit`, `rate_year`, `effective_date_basis`, `soc_code`, `document_number`, `occupation_title`, `worker_type`, `skill_level`, `last_seen`

</details>

### business_dynamics_county

2,938,480 rows. One row is one county, sector and year. Years 1978 to 2023. Openings, closings and job turnover, 1978 to 2023. sector='total' is all sectors: do not add it to the others. Withheld values are null, with the reason in suppression_flags.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `sector`, `firms`, `estabs`, `emp`, `denom`, `estabs_entry`, `estabs_entry_rate`, `estabs_exit`, `estabs_exit_rate`, `job_creation`, `job_creation_births`, `job_creation_continuers`, `job_creation_rate_births`, `job_creation_rate`, `job_destruction`, `job_destruction_deaths`, `job_destruction_continuers`, `job_destruction_rate_deaths`, `job_destruction_rate`, `net_job_creation`, `net_job_creation_rate`, `reallocation_rate`, `firmdeath_firms`, `firmdeath_estabs`, `firmdeath_emp`, `suppression_flags`, `last_seen`

</details>

### county_business_patterns

5,145,465 rows. One row is one county, industry and year. Years 1986 to 2023. Codes nest: never add levels. SIC codes to 1997, NAICS from 1998, not matched to each other. From 2017 the Census drops county industries with under 3 sites, so a missing row is not zero and counts step down. State FIPS + 999 rows are statewide. Job counts are null when withheld.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `code_system`, `naics_code`, `sic_code`, `is_total`, `establishments`, `employment_flag`, `employment_mar12`, `emp_noise_flag`, `payroll_q1_usd_thousands`, `qp1_noise_flag`, `payroll_annual_usd_thousands`, `ap_noise_flag`, `estabs_n1_4`, `estabs_n5_9`, `estabs_n10_19`, `estabs_n20_49`, `estabs_n50_99`, `estabs_n100_249`, `estabs_n250_499`, `estabs_n500_999`, `estabs_n1000`, `estabs_n1000_1`, `estabs_n1000_2`, `estabs_n1000_3`, `estabs_n1000_4`, `last_seen`

</details>

### ers_county_codes

107,527 rows. One row is one county, scheme and attribute. Years 2015 to 2025. Rural-urban codes 2023, urban influence 2024, county typology 2025 and 2015. Filter on attribute (RUCC_2023, High_Farming_2025). Text labels are in value_text. 99 means not rated. Do not compare the 2015 and 2025 flags as change over time: the rules differ.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `scheme`, `year`, `attribute`, `value`, `value_text`, `last_seen`

</details>

### food_access_atlas

324,888 rows. One row is one census tract. Years 2019 to 2025. 2019 and 2025 editions: filter period. Sum tract counts, don't average percents.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `tract_fips`, `period`, `urban`, `pop2010`, `ohu2010`, `groupquartersflag`, `numgqtrs`, `pctgqtrs`, `lilatracts_1and10`, `lilatracts_halfand10`, `lilatracts_1and20`, `lilatracts_vehicle`, `hunvflag`, `lowincometracts`, `povertyrate`, `medianfamilyincome`, `la1and10`, `lahalfand10`, `la1and20`, `latracts_half`, `latracts1`, `latracts10`, `latracts20`, `latractsvehicle_20`, `lapop1_10`, `lapop05_10`, `lapop1_20`, `lalowi1_10`, `lalowi05_10`, `lalowi1_20`, `lapophalf`, `lapophalfshare`, `lalowihalf`, `lalowihalfshare`, `lakidshalf`, `lakidshalfshare`, `laseniorshalf`, `laseniorshalfshare`, `lawhitehalf`, `lawhitehalfshare`, `lablackhalf`, `lablackhalfshare`, `laasianhalf`, `laasianhalfshare`, `lanhopihalf`, `lanhopihalfshare`, `laaianhalf`, `laaianhalfshare`, `laomultirhalf`, `laomultirhalfshare`, `lahisphalf`, `lahisphalfshare`, `lahunvhalf`, `lahunvhalfshare`, `lasnaphalf`, `lasnaphalfshare`, `lapop1`, `lapop1share`, `lalowi1`, `lalowi1share`, `lakids1`, `lakids1share`, `laseniors1`, `laseniors1share`, `lawhite1`, `lawhite1share`, `lablack1`, `lablack1share`, `laasian1`, `laasian1share`, `lanhopi1`, `lanhopi1share`, `laaian1`, `laaian1share`, `laomultir1`, `laomultir1share`, `lahisp1`, `lahisp1share`, `lahunv1`, `lahunv1share`, `lasnap1`, `lasnap1share`, `lapop10`, `lapop10share`, `lalowi10`, `lalowi10share`, `lakids10`, `lakids10share`, `laseniors10`, `laseniors10share`, `lawhite10`, `lawhite10share`, `lablack10`, `lablack10share`, `laasian10`, `laasian10share`, `lanhopi10`, `lanhopi10share`, `laaian10`, `laaian10share`, `laomultir10`, `laomultir10share`, `lahisp10`, `lahisp10share`, `lahunv10`, `lahunv10share`, `lasnap10`, `lasnap10share`, `lapop20`, `lapop20share`, `lalowi20`, `lalowi20share`, `lakids20`, `lakids20share`, `laseniors20`, `laseniors20share`, `lawhite20`, `lawhite20share`, `lablack20`, `lablack20share`, `laasian20`, `laasian20share`, `lanhopi20`, `lanhopi20share`, `laaian20`, `laaian20share`, `laomultir20`, `laomultir20share`, `lahisp20`, `lahisp20share`, `lahunv20`, `lahunv20share`, `lasnap20`, `lasnap20share`, `tractlowi`, `tractkids`, `tractseniors`, `tractwhite`, `tractblack`, `tractasian`, `tractnhopi`, `tractaian`, `tractomultir`, `tracthispanic`, `tracthunv`, `tractsnap`, `dd_sram_lilatracts_1and10`, `dd_sram_lilatracts_halfand10`, `dd_sram_lilatracts_1and20`, `dd_sram_lilatracts_vehicle`, `dd_sram_hunvflag`, `dd_sram_la1and10`, `dd_sram_lahalfand10`, `dd_sram_la1and20`, `dd_sram_latracts_half`, `dd_sram_latracts1`, `dd_sram_latracts10`, `dd_sram_latracts20`, `dd_sram_latractsvehicle_20`, `dd_sram_lapop1_10`, `dd_sram_lapop05_10`, `dd_sram_lapop1_20`, `dd_sram_lalowi1_10`, `dd_sram_lalowi05_10`, `dd_sram_lalowi1_20`, `dd_sram_lapophalf`, `dd_sram_lapophalfshare`, `dd_sram_lalowihalf`, `dd_sram_lalowihalfshare`, `dd_sram_lakidshalf`, `dd_sram_lakidshalfshare`, `dd_sram_laseniorshalf`, `dd_sram_laseniorshalfshare`, `dd_sram_lawhitehalf`, `dd_sram_lawhitehalfshare`, `dd_sram_lablackhalf`, `dd_sram_lablackhalfshare`, `dd_sram_laasianhalf`, `dd_sram_laasianhalfshare`, `dd_sram_lanhopihalf`, `dd_sram_lanhopihalfshare`, `dd_sram_laaianhalf`, `dd_sram_laaianhalfshare`, `dd_sram_laomultirhalf`, `dd_sram_laomultirhalfshare`, `dd_sram_lahisphalf`, `dd_sram_lahisphalfshare`, `dd_sram_lahunvhalf`, `dd_sram_lahunvhalfshare`, `dd_sram_lasnaphalf`, `dd_sram_lasnaphalfshare`, `dd_sram_laveteranhalf`, `dd_sram_laveteranhalfshare`, `dd_sram_lapop1`, `dd_sram_lapop1share`, `dd_sram_lalowi1`, `dd_sram_lalowi1share`, `dd_sram_lakids1`, `dd_sram_lakids1share`, `dd_sram_laseniors1`, `dd_sram_laseniors1share`, `dd_sram_lawhite1`, `dd_sram_lawhite1share`, `dd_sram_lablack1`, `dd_sram_lablack1share`, `dd_sram_laasian1`, `dd_sram_laasian1share`, `dd_sram_lanhopi1`, `dd_sram_lanhopi1share`, `dd_sram_laaian1`, `dd_sram_laaian1share`, `dd_sram_laomultir1`, `dd_sram_laomultir1share`, `dd_sram_lahisp1`, `dd_sram_lahisp1share`, `dd_sram_lahunv1`, `dd_sram_lahunv1share`, `dd_sram_lasnap1`, `dd_sram_lasnap1share`, `dd_sram_laveteran1`, `dd_sram_laveteran1share`, `dd_sram_lapop10`, `dd_sram_lapop10share`, `dd_sram_lalowi10`, `dd_sram_lalowi10share`, `dd_sram_lakids10`, `dd_sram_lakids10share`, `dd_sram_laseniors10`, `dd_sram_laseniors10share`, `dd_sram_lawhite10`, `dd_sram_lawhite10share`, `dd_sram_lablack10`, `dd_sram_lablack10share`, `dd_sram_laasian10`, `dd_sram_laasian10share`, `dd_sram_lanhopi10`, `dd_sram_lanhopi10share`, `dd_sram_laaian10`, `dd_sram_laaian10share`, `dd_sram_laomultir10`, `dd_sram_laomultir10share`, `dd_sram_lahisp10`, `dd_sram_lahisp10share`, `dd_sram_lahunv10`, `dd_sram_lahunv10share`, `dd_sram_lasnap10`, `dd_sram_lasnap10share`, `dd_sram_laveteran10`, `dd_sram_laveteran10share`, `dd_sram_lapop20`, `dd_sram_lapop20share`, `dd_sram_lalowi20`, `dd_sram_lalowi20share`, `dd_sram_lakids20`, `dd_sram_lakids20share`, `dd_sram_laseniors20`, `dd_sram_laseniors20share`, `dd_sram_lawhite20`, `dd_sram_lawhite20share`, `dd_sram_lablack20`, `dd_sram_lablack20share`, `dd_sram_laasian20`, `dd_sram_laasian20share`, `dd_sram_lanhopi20`, `dd_sram_lanhopi20share`, `dd_sram_laaian20`, `dd_sram_laaian20share`, `dd_sram_laomultir20`, `dd_sram_laomultir20share`, `dd_sram_lahisp20`, `dd_sram_lahisp20share`, `dd_sram_lahunv20`, `dd_sram_lahunv20share`, `dd_sram_lasnap20`, `dd_sram_lasnap20share`, `dd_sram_laveteran20`, `dd_sram_laveteran20share`, `sd_sram_lilatracts_1and10`, `sd_sram_lilatracts_halfand10`, `sd_sram_lilatracts_1and20`, `sd_sram_lilatracts_vehicle`, `sd_sram_hunvflag`, `sd_sram_la1and10`, `sd_sram_lahalfand10`, `sd_sram_la1and20`, `sd_sram_latracts_half`, `sd_sram_latracts1`, `sd_sram_latracts10`, `sd_sram_latracts20`, `sd_sram_latractsvehicle_20`, `sd_sram_lapop1_10`, `sd_sram_lapop05_10`, `sd_sram_lapop1_20`, `sd_sram_lalowi1_10`, `sd_sram_lalowi05_10`, `sd_sram_lalowi1_20`, `sd_sram_lapophalf`, `sd_sram_lapophalfshare`, `sd_sram_lalowihalf`, `sd_sram_lalowihalfshare`, `sd_sram_lakidshalf`, `sd_sram_lakidshalfshare`, `sd_sram_laseniorshalf`, `sd_sram_laseniorshalfshare`, `sd_sram_lawhitehalf`, `sd_sram_lawhitehalfshare`, `sd_sram_lablackhalf`, `sd_sram_lablackhalfshare`, `sd_sram_laasianhalf`, `sd_sram_laasianhalfshare`, `sd_sram_lanhopihalf`, `sd_sram_lanhopihalfshare`, `sd_sram_laaianhalf`, `sd_sram_laaianhalfshare`, `sd_sram_laomultirhalf`, `sd_sram_laomultirhalfshare`, `sd_sram_lahisphalf`, `sd_sram_lahisphalfshare`, `sd_sram_lahunvhalf`, `sd_sram_lahunvhalfshare`, `sd_sram_lasnaphalf`, `sd_sram_lasnaphalfshare`, `sd_sram_laveteranhalf`, `sd_sram_laveteranhalfshare`, `sd_sram_lapop1`, `sd_sram_lapop1share`, `sd_sram_lalowi1`, `sd_sram_lalowi1share`, `sd_sram_lakids1`, `sd_sram_lakids1share`, `sd_sram_laseniors1`, `sd_sram_laseniors1share`, `sd_sram_lawhite1`, `sd_sram_lawhite1share`, `sd_sram_lablack1`, `sd_sram_lablack1share`, `sd_sram_laasian1`, `sd_sram_laasian1share`, `sd_sram_lanhopi1`, `sd_sram_lanhopi1share`, `sd_sram_laaian1`, `sd_sram_laaian1share`, `sd_sram_laomultir1`, `sd_sram_laomultir1share`, `sd_sram_lahisp1`, `sd_sram_lahisp1share`, `sd_sram_lahunv1`, `sd_sram_lahunv1share`, `sd_sram_lasnap1`, `sd_sram_lasnap1share`, `sd_sram_laveteran1`, `sd_sram_laveteran1share`, `sd_sram_lapop10`, `sd_sram_lapop10share`, `sd_sram_lalowi10`, `sd_sram_lalowi10share`, `sd_sram_lakids10`, `sd_sram_lakids10share`, `sd_sram_laseniors10`, `sd_sram_laseniors10share`, `sd_sram_lawhite10`, `sd_sram_lawhite10share`, `sd_sram_lablack10`, `sd_sram_lablack10share`, `sd_sram_laasian10`, `sd_sram_laasian10share`, `sd_sram_lanhopi10`, `sd_sram_lanhopi10share`, `sd_sram_laaian10`, `sd_sram_laaian10share`, `sd_sram_laomultir10`, `sd_sram_laomultir10share`, `sd_sram_lahisp10`, `sd_sram_lahisp10share`, `sd_sram_lahunv10`, `sd_sram_lahunv10share`, `sd_sram_lasnap10`, `sd_sram_lasnap10share`, `sd_sram_laveteran10`, `sd_sram_laveteran10share`, `sd_sram_lapop20`, `sd_sram_lapop20share`, `sd_sram_lalowi20`, `sd_sram_lalowi20share`, `sd_sram_lakids20`, `sd_sram_lakids20share`, `sd_sram_laseniors20`, `sd_sram_laseniors20share`, `sd_sram_lawhite20`, `sd_sram_lawhite20share`, `sd_sram_lablack20`, `sd_sram_lablack20share`, `sd_sram_laasian20`, `sd_sram_laasian20share`, `sd_sram_lanhopi20`, `sd_sram_lanhopi20share`, `sd_sram_laaian20`, `sd_sram_laaian20share`, `sd_sram_laomultir20`, `sd_sram_laomultir20share`, `sd_sram_lahisp20`, `sd_sram_lahisp20share`, `sd_sram_lahunv20`, `sd_sram_lahunv20share`, `sd_sram_lasnap20`, `sd_sram_lasnap20share`, `sd_sram_laveteran20`, `sd_sram_laveteran20share`, `pop2020`, `ohu2020`, `tractveteran`, `tracttribalarea`, `last_seen`

</details>

### food_environment_atlas

957,753 rows. One row is one county and variable. Years 2012 to 2023. Year is in the variable name. A name ending in * is a state figure copied to every county.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `frequency`, `series`, `value`, `unit`, `value_flag`, `variable_name`, `category`, `last_seen`

</details>

### food_security_state

104 rows. One row is one state and multi-year average. Years 2022. Overlapping years.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `period`, `period_end`, `frequency`, `series`, `value`, `unit`, `margin_of_error_pct_points`, `differs_from_us`, `households_avg`, `households_interviewed`, `last_seen`

</details>

### population_county

113,134 rows. One row is one county and year. Years 1990 to 2025. 1990 to 2025. Series break between 2019 and 2020. Old Connecticut counties before 2020.

<details><summary>Columns</summary>

`part`, `source_id`, `county`, `county_fips`, `source_name`, `source_url`, `state_name`, `year`, `period`, `frequency`, `population`, `births`, `deaths`, `net_domestic_migration`, `net_international_migration`, `vintage`, `last_seen`

</details>

### poverty_county

102,211 rows. One row is one county or state and year. Years 1989 to 2025. Filter geo_level='county'. Skip 1989 child rates.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `geo_level`, `period`, `frequency`, `series`, `poverty_count`, `poverty_pct`, `poverty_count_0_17`, `poverty_pct_0_17`, `poverty_count_5_17`, `poverty_pct_5_17`, `median_household_income`, `poverty_count_ci90_low`, `poverty_count_ci90_high`, `poverty_pct_ci90_low`, `poverty_pct_ci90_high`, `poverty_count_0_17_ci90_low`, `poverty_count_0_17_ci90_high`, `poverty_pct_0_17_ci90_low`, `poverty_pct_0_17_ci90_high`, `poverty_count_5_17_ci90_low`, `poverty_count_5_17_ci90_high`, `poverty_pct_5_17_ci90_low`, `poverty_pct_5_17_ci90_high`, `median_household_income_ci90_low`, `median_household_income_ci90_high`, `unit`, `last_seen`

</details>

### qcew_county

1,291,586 rows. One row is one county, industry, owner and quarter or year. Years 2001 to 2026. Filter frequency='annual', ownership_code='5' and disclosure_code is null. Industries nest (3116 is inside 311): never sum levels.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `frequency`, `series`, `naics`, `ownership_code`, `disclosure_code`, `establishments`, `employment`, `total_wages_usd`, `avg_weekly_wage_usd`, `avg_annual_pay_usd`, `unit`, `employment_month1`, `employment_month2`, `last_seen`

</details>

### school_meals_state

1,312 rows. One row is one state, program and year. Years 1968 to 2026.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `period`, `frequency`, `series`, `program`, `value`, `unit`, `fiscal_year`, `last_seen`

</details>

### snap_participation

229,182 rows. One row is one area and month. Years 1968 to 2026. Filter geo_level. County rows are January and July only and have some gross errors: county_year has them removed.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `frequency`, `series`, `geo_level`, `substate_code`, `substate_name`, `persons_public_assistance`, `persons_non_public_assistance`, `persons`, `households_public_assistance`, `households_non_public_assistance`, `households`, `benefits_usd`, `last_seen`

</details>

### wic_participation

81,142 rows. One row is one state or agency and month. Years 2021 to 2026. TOTAL and US rows both hold the national figure, and regions such as Mountain Plains add up states. Use agency = 'US' for the country. Never sum across agencies.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `period`, `frequency`, `series`, `agency`, `value`, `unit`, `last_seen`

</details>

## Land

### afida_foreign_land

129,660 rows. One row is one county, country or holding and year, by part. Years 2010 to 2024. Three overlapping cuts: use only one of part like 'county_%', 'country_%' or 'holdings_%'. Self-reported. Wind and solar leases count. Only the county and state sums by country are here, not the individual holdings.

Left out of this copy: `name_blanked`, `owner_id`, `parcel_id`.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `holder_country`, `holder_country_code`, `parcels`, `us_corporation_acres`, `acres`, `crop_acres`, `pasture_acres`, `forest_acres`, `other_ag_acres`, `non_ag_acres`, `ag_acres`, `value_at_acquisition_usd`, `period`, `as_of`, `frequency`, `value`, `unit`, `last_seen`

</details>

### blm_allotments

21,001 rows. One row is one BLM grazing allotment. No permit holders.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `source_name`, `source_url`, `allotment_number`, `admin_state`, `admin_office_code`, `admin_unit_code`, `st_allot`, `gis_acres`, `active_date`, `last_edited`, `global_id`, `source_parts`, `geometry`, `last_seen`

</details>

### building_permits_county

108,943 rows. One row is one county and year. Years 1990 to 2025. New homes permitted, 1990 on. Columns without a suffix include estimates for places that did not report; _reported ones do not.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `county_name_source`, `year`, `period`, `frequency`, `region_code`, `division_code`, `in_2023_boundaries`, `bldgs_1unit`, `units_1unit`, `value_usd_1unit`, `bldgs_2units`, `units_2units`, `value_usd_2units`, `bldgs_3_4units`, `units_3_4units`, `value_usd_3_4units`, `bldgs_5plus_units`, `units_5plus_units`, `value_usd_5plus_units`, `bldgs_total`, `units_total`, `value_usd_total`, `bldgs_1unit_reported`, `units_1unit_reported`, `value_usd_1unit_reported`, `bldgs_2units_reported`, `units_2units_reported`, `value_usd_2units_reported`, `bldgs_3_4units_reported`, `units_3_4units_reported`, `value_usd_3_4units_reported`, `bldgs_5plus_units_reported`, `units_5plus_units_reported`, `value_usd_5plus_units_reported`, `bldgs_total_reported`, `units_total_reported`, `value_usd_total_reported`, `unit`, `last_seen`

</details>

### cropland_county

2,110,094 rows. One row is one county, year and crop, from satellite images. Years 2007 to 2025. Filter is_group_total=0 or acres double. Double-cropped land has its own classes. National from 2008.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `cdl_code`, `crop`, `is_group_total`, `acres`, `last_seen`

</details>

### crp_enrollment_county

129,267 rows. One row is one county (or state) and fiscal year. Filter level='county'. State rows sit in the same table.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `level`, `fiscal_year`, `acres_enrolled`, `rental_payments_usd`, `avg_rent_usd_per_acre`, `practice_cp1_grass_plantings_introd`, `practice_cp2_grass_plantings_native`, `practice_cp3_tree_plantings_softwoods`, `practice_cp3a_tree_plantings_longleaf_pine`, `practice_cp3a_tree_plantings_hardwoods`, `practice_cp4d_wildlife_habitat`, `practice_cp4b_wildlife_corridors`, `practice_cp5_field_windbreaks`, `practice_cp6_cp7_diversions_erosion_control_struc`, `practice_cp8_grass_waterways`, `practice_cp9_shallow_water_for_wildlife`, `practice_cp10_existing_grass`, `practice_cp11_existing_trees`, `practice_cp12_wildlife_food_plots`, `practice_cp15_contour_grass_strips`, `practice_cp16_shelter_belts`, `practice_cp17_living_snow_fences`, `practice_cp18_salinity_reducing_vegetation`, `practice_cp21_filter_strips`, `practice_cp22_riparian_buffers`, `practice_cp23_wetland_restoration`, `practice_cp23_wetland_restoration_floodplain`, `practice_cp23a_wetland_restoration_non_floodplain`, `practice_cp24_cross_wind_trap_strips`, `practice_cp25_rare_and_declining_habitat`, `practice_cp27_farmable_wetland_program_wetland`, `practice_cp28_farmable_wetland_program_buffer`, `practice_cp29_marginal_pasture_buffers_wildlife`, `practice_cp30_marginal_pasture_buffers_wetland`, `practice_cp31_bottomland_hardwood_trees`, `practice_cp33_upland_bird_habitat_buffers`, `practice_cp36_longleaf_pine`, `practice_cp37_duck_nesting_habitat`, `practice_cp38_state_acres_for_wildlife_enhancement`, `practice_cp39_farmable_wetland_program_construc_ted_we`, `practice_cp40_farmable_wetland_program_aquacul_ture_we`, `practice_cp41_farmable_wetland_program_flooded_prairie`, `practice_cp42_pollinator_habitat`, `practice_cp43_prairie_strips`, `practice_cp87_crp_grasslands_introduced_grasses`, `practice_cp88_crp_grasslands_native_grasses`, `practice_cp90_soil_health_perrenial_conserv_cover`, `total_practice_acres`, `signup_type`, `as_of`, `contracts`, `farms`, `annual_rental_payments_usd`, `last_seen`

</details>

### crp_expirations

29,581 rows. One row is one county or state and expiry year. Filter level. County figures are as of January 2021; states are current.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `level`, `fiscal_year`, `acres_expiring`, `as_of`, `acres_regular_continuous`, `acres_crep`, `acres_fwp`, `acres_heli`, `acres_continuous_safe`, `acres_shipp`, `acres_clear30`, `acres_general`, `acres_general_signup_safe`, `acres_grasslands`, `acres_total`, `last_seen`

</details>

### house_price_index_county

106,252 rows. One row is one county and year. Years 1975 to 2025. Shows growth, not price level. hpi has a different base year in each county: use annual_change_pct or hpi_base_2000 to compare counties.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `county_name_source`, `year`, `period`, `frequency`, `annual_change_pct`, `hpi`, `hpi_base_1990`, `hpi_base_2000`, `unit`, `last_seen`

</details>

### irrigated_acres_county

90,161 rows. One row is one county and year. Years 1997 to 2025. Satellite estimate, high in the Plains.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `period`, `frequency`, `series`, `value`, `unit`, `irrigated_pixels`, `county_area_acres`, `last_seen`

</details>

### nass_cash_rents_county

51,732 rows. One row is one county, year and rent type. Years 2016 to 2026. Survey; gaps by year.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `reference_period`, `sector`, `commodity`, `class`, `statistic`, `unit`, `item`, `domain`, `value`, `cv_pct`, `ag_district`, `load_time`, `last_seen`

</details>

### soil_productivity_county

3,212 rows. One row is one county. National Commodity Crop Productivity Index, 0 to 1, overall and by crop group. Skip counties where scored_share_pct is low.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `survey_county_symbol`, `surveyed_acres`, `survey_areas`, `nccpi3_all`, `nccpi3_all_scored_acres`, `nccpi3_corn`, `nccpi3_corn_scored_acres`, `nccpi3_soybeans`, `nccpi3_soybeans_scored_acres`, `nccpi3_small_grains`, `nccpi3_small_grains_scored_acres`, `nccpi3_cotton`, `nccpi3_cotton_scored_acres`, `scored_share_pct`, `aws_0_150cm`, `aws_share_pct`, `slope_gradient_pct`, `last_seen`

</details>

### soils_county

67,639 rows. One row is one county and soil category. Pick one measure (prime_summary, farmland_class, capability_class_nonirrigated, drainage_class); each adds to 100% by itself.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `survey_county_symbol`, `measure`, `category`, `acres`, `share_of_surveyed_pct`, `county_surveyed_acres`, `mapunit_overlaps_without_acres`, `last_seen`

</details>

### usfs_allotments

7,977 rows. One row is one Forest Service allotment.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `forest_name`, `admin_org_id`, `admin_org_name`, `managing_org_id`, `managing_org_name`, `allot_cn`, `allot_id`, `allot_name`, `allot_status`, `bison`, `cattle`, `donkey_and_burro`, `goats`, `horses`, `llamas`, `mule`, `sheep`, `swine`, `nepa_dec_approved_fy`, `amp_approved_fy`, `allot_nfs_acres`, `allot_waived_acres`, `allot_other_acres`, `allot_total_acres`, `gis_acres`, `rev_date`, `data_source`, `accuracy`, `source_records`, `permit_count`, `aum_active_lines_sum`, `head_months_active_lines_sum`, `permit_types`, `geometry`, `last_seen`

</details>

## Insurance, programs and credit

### ag_banks

296,467 rows. One row is one bank and year-end. Years 1984 to 2026. Located at head office, not where it lends.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `cert`, `name_at_report_date`, `city_at_report_date`, `state_at_report_date`, `report_date`, `period`, `unit`, `total_assets`, `deposits`, `equity_capital`, `net_income_ytd`, `gross_loans`, `farm_loans`, `farmland_loans`, `farm_loans_past_due_30_89`, `farm_loans_past_due_90`, `farm_loans_nonaccrual`, `farmland_past_due_30_89`, `farmland_past_due_90`, `farmland_nonaccrual`, `ag_loan_share_pct`, `ag_bank_25pct`, `geo_flag`, `last_seen`

</details>

### ag_banks_totals

2,223 rows. One row is one state or US total per date. Years 1984 to 2026.

<details><summary>Columns</summary>

`part`, `source_id`, `source_name`, `source_url`, `period`, `frequency`, `report_date`, `series`, `fdic_field`, `value`, `unit`, `reporting_banks`, `last_seen`

</details>

### disaster_declarations

70,702 rows. One row is one county and FEMA disaster. Years 1953 to 2026. Count distinct disaster_number. Statewide ones have no county. Includes COVID-19.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `disaster_number`, `declaration_code`, `declaration_type`, `incident_type`, `designated_area`, `declaration_date`, `fiscal_year`, `incident_begin`, `incident_end`, `closeout_date`, `ih_program`, `ia_program`, `pa_program`, `hm_program`, `tribal_request`, `place_code`, `request_number`, `incident_id`, `fema_record_id`, `last_seen`

</details>

### farm_bankruptcies

19,484 rows. One row is one court district and period. Years 1996 to 2026. Overlapping 12-month windows: use one window_months value and don't sum.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `district`, `period`, `period_end`, `window_months`, `frequency`, `value`, `unit`, `source_file`, `last_seen`

</details>

### farm_credit_institutions

3,510 rows. One row is one Farm Credit lender and quarter. Years 2015 to 2026. Balances: don't sum across quarters.

Left out of this copy: `mail_address`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `city`, `state`, `source_name`, `source_url`, `uninum`, `period`, `frequency`, `address`, `zip`, `system_code`, `district_code`, `association_code`, `unit`, `cash`, `total_assets`, `net_loans`, `allowance_credit_losses`, `nonaccrual_balance_sheet`, `other_property_owned`, `total_liabilities`, `net_worth`, `systemwide_debt_outstanding`, `notes_payable_fcs`, `interest_income_ytd`, `interest_expense_ytd`, `net_interest_income_ytd`, `provision_loan_losses_ytd`, `noninterest_income_ytd`, `noninterest_expense_ytd`, `pretax_income_ytd`, `net_income_ytd`, `patronage_paid_ytd`, `loans_ag_real_estate`, `loans_production_intermediate`, `loans_cooperatives`, `loans_processing_marketing`, `loans_farm_related_business`, `loans_communications`, `loans_energy`, `loans_water_waste`, `loans_rural_residence`, `loans_international`, `loans_lease_receivables`, `loans_direct_to_associations`, `loans_discounted_to_ofis`, `loans_by_type_total`, `gross_loans`, `loans_past_due_30_89`, `loans_past_due_90`, `nonaccrual_loans`, `restructured_accruing`, `accruing_90_past_due`, `nonperforming_loans`, `number_of_loans`, `value`, `net_worth_to_assets_pct`, `nonperforming_pct_loans`, `capital_stock`, `allocated_surplus`, `unallocated_retained_earnings`, `paid_in_capital`, `total_investments`, `last_seen`

</details>

### farm_program_spending

882,363 rows. One row is one place, program and fiscal year. Years 2007 to 2025. geo_basis has three overlapping views (recipient, place_of_performance, state_only): use one. Loans and grants are mixed.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `frequency`, `fiscal_year`, `series`, `cfda_number`, `program`, `sub_agency`, `geo_basis`, `recipient_type`, `value`, `unit`, `award_count`, `transaction_count`, `aggregate_record_count`, `loan_face_value`, `loan_subsidy_cost`, `partial_year`, `last_seen`

</details>

### federal_food_contracts

8,947,995 rows. One row is one contract award. 8.9M rows. obligated_amount is net and lifetime; obligated_fyNNNN is by year. county_fips is the seller's address, pop_county_fips where work is done.

Left out of this copy: `name`, `name_withheld`, `uei`, `recipient_parent_name`, `award_description`.

<details><summary>Columns</summary>

`part`, `source_id`, `city`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `zip`, `award_id`, `parent_award_id`, `recipient_country`, `pop_city`, `pop_state`, `pop_zip`, `pop_county`, `pop_county_fips`, `pop_country`, `awarding_agency`, `awarding_sub_agency`, `awarding_office`, `funding_agency`, `funding_sub_agency`, `psc`, `psc_description`, `psc_codes_all`, `naics`, `naics_description`, `award_type`, `obligated_amount`, `total_dollars_obligated_reported`, `potential_value`, `current_value`, `obligated_fy2017`, `obligated_fy2018`, `obligated_fy2019`, `obligated_fy2020`, `obligated_fy2021`, `obligated_fy2022`, `obligated_fy2023`, `obligated_fy2024`, `obligated_fy2025`, `obligated_fy2026`, `obligated_fy2027`, `start_date`, `end_date`, `potential_end_date`, `first_action_date`, `last_action_date`, `last_action_type`, `action_count`, `cancellation_only`, `no_positive_obligation`, `net_negative`, `set_aside_code`, `set_aside`, `extent_competed`, `business_size`, `small_business`, `flour_grain`, `flour_grain_basis`, `last_seen`

</details>

### fsa_farm_loans

8,013 rows. One row is one state, year and loan program. Years 2016 to 2024.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `area_name`, `period`, `frequency`, `fiscal_year`, `borrower_group`, `loan_program`, `loans_obligated`, `value`, `unit`, `report_url`, `last_seen`

</details>

### fsa_payments_county

449,136 rows. One row is one county, program and year. Years 2004 to 2025. Program names change over time. 2004 to 2007 are partial.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `frequency`, `year`, `series`, `program_code`, `program`, `fsa_state_code`, `fsa_county_code`, `fsa_county_name`, `county_match`, `value`, `unit`, `payment_count`, `year_incomplete`, `last_seen`

</details>

### organic_crop_insurance_county

533,198 rows. One row is one county, crop, type and organic status per year. Years 1999 to 2027. Insured acres only. For crop totals filter type_code='*'; never add those to the type rows. "other" (not organic) exists only at type_code='*'. Organic is fully coded from 2011: treat earlier years as unknown. 2026 and 2027 are unfinished. Names change case: match on commodity_code or upper(commodity). County 999 rows have no county_fips.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `state_fips`, `commodity_code`, `commodity`, `type_code`, `type_name`, `organic_status`, `acres`, `non_acre_quantity`, `liability`, `premium`, `indemnity`, `loss_ratio`, `year_incomplete`, `organic_coding`, `last_seen`

</details>

### rma_cause_of_loss

1,221,375 rows. One row is one county, crop, cause and year. Years 1989 to 2026. Payout totals match rma_summary_of_business. Premium and liability here cover only policies in these loss records: take exposure from rma_summary_of_business.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `frequency`, `year`, `rma_state_code`, `rma_county_code`, `commodity_code`, `commodity`, `cause_code`, `cause`, `source_lines`, `policies_earning_premium`, `policies_indemnified`, `net_planted_quantity`, `net_endorsed_acres`, `liability`, `total_premium`, `producer_premium`, `subsidy`, `indemnity`, `acres_lost`, `value`, `unit`, `loss_ratio`, `last_seen`

</details>

### rma_summary_of_business

4,353,434 rows. One row is one county, crop, plan and coverage level per year. Years 1989 to 2027. Crop names change case between eras (CORN, Corn): use lower(commodity). 2026 is not settled.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `frequency`, `year`, `rma_state_code`, `rma_county_code`, `commodity_code`, `commodity`, `insurance_plan_code`, `insurance_plan`, `coverage_category`, `delivery_type`, `quantity_type`, `coverage_level`, `policies_sold`, `policies_earning_premium`, `policies_indemnified`, `units_earning_premium`, `units_indemnified`, `net_reported_quantity`, `endorsed_companion_acres`, `liability`, `total_premium`, `subsidy`, `state_private_subsidy`, `additional_subsidy`, `efa_premium_discount`, `indemnity`, `loss_ratio`, `last_seen`

</details>

### sba_loans_food_farm

332,437 rows. One row is one 7(a) or 504 loan to a food or farm business. Leave out loan_status CANCLD, NOT FUNDED and COMMIT (never paid out). EXEMPT hides the outcome, so failure rates cover only PIF, P I F and CHGOFF. Loans with no industry code are missing, about half of 7(a) loans before 2000. No borrower names.

<details><summary>Columns</summary>

`part`, `source_id`, `city`, `state`, `county`, `county_fips`, `status`, `source_name`, `source_url`, `program`, `zip`, `project_county`, `project_state`, `naics_code`, `naics_description`, `approval_date`, `approval_fy`, `approval_year`, `amount_usd`, `sba_guaranteed_usd`, `third_party_usd`, `term_months`, `jobs_supported`, `loan_status`, `chargeoff_date`, `chargeoff_usd`, `paid_in_full_date`, `lender_name`, `third_party_lender_name`, `franchise_name`, `business_type`, `business_age`, `as_of_date`, `last_seen`

</details>

### state_ag_exports

35,802 rows. One row is one state, commodity and year. Years 2000 to 2025. Estimated export value in million dollars, 2000 to 2025. Shared out by where the crop was grown, not shipped from. "Total ..." commodities and the United States rows are sums: do not add them in.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `year`, `state_name`, `commodity`, `unit`, `value`, `last_seen`

</details>

### usda_disaster_designations

80,449 rows. One row is one county and USDA designation. crop_year has some '#REF!' text from the source. County role is primary or contiguous. No 2021 secretarial file.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `fips_as_published`, `period`, `crop_year`, `frequency`, `designation_type`, `designation_number`, `amendment`, `county_role`, `designation_code`, `causes`, `drought`, `description`, `approval_date`, `begin_date`, `end_date`, `geo_type`, `sheet`, `last_seen`

</details>

## Animal and plant health

### animal_disease_events

53,761 rows. One row is one case or event. Years 2010 to 2026. Several diseases and sources: filter part and disease.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `status`, `source_name`, `source_url`, `herd_id`, `period`, `frequency`, `value`, `unit`, `series`, `disease`, `date_detected_raw`, `method`, `herd_type`, `herd_status`, `quarantine`, `country`, `admin1`, `admin2`, `species`, `animal_id`, `case_type`, `domestic_status`, `animal_class`, `source_column`, `last_seen`

</details>

### hpai_livestock

1,239 rows. One row is one infected herd. Years 2024 to 2026.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `special_id`, `state_name`, `period`, `frequency`, `value`, `unit`, `series`, `production_type`, `last_seen`

</details>

### hpai_mammals

31 rows. One row is one mammal detection. Years 2022 to 2026.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `event_id`, `country`, `state_name`, `period`, `end_date`, `frequency`, `value`, `unit`, `series`, `species`, `species_class`, `species_order`, `captive`, `population_count`, `sick_count`, `dead_count`, `species_diagnoses`, `event_diagnoses`, `event_type`, `event_status`, `record_complete`, `event_affected_count`, `event_start`, `hpai_suspect_only`, `diagnosis_level`, `last_seen`

</details>

### hpai_poultry

2,352 rows. One row is one infected flock. Years 2022 to 2026. value is birds affected.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `special_id`, `state_name`, `period`, `frequency`, `value`, `unit`, `series`, `production_type`, `flock_class`, `control_area_released`, `control_area_released_raw`, `last_seen`

</details>

### hpai_wild_birds

17,619 rows. One row is one wild bird detection. Years 2021 to 2026. Sampling effort varies.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `state_name`, `watershed`, `period`, `frequency`, `value`, `unit`, `series`, `iav`, `h5`, `h7`, `pathogenicity`, `hpai_positive`, `event_id`, `country`, `end_date`, `species`, `species_class`, `species_order`, `captive`, `population_count`, `sick_count`, `dead_count`, `sick_count_estimated`, `dead_count_estimated`, `species_diagnoses`, `event_diagnoses`, `event_type`, `event_status`, `record_complete`, `event_affected_count`, `event_start`, `hpai_suspect_only`, `diagnosis_level`, `last_seen`

</details>

### invasive_pest_county

40,746 rows. One row is one pest and county. Years 1918 to 2026. Presence or quarantine, not severity. Only the USDA rows are here.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `status`, `source_name`, `source_url`, `pest`, `series`, `period`, `year_first_detected_raw`, `frequency`, `value`, `unit`, `quarantine_unit`, `quarantine_name`, `statewide`, `modified_date`, `removed_date`, `square_miles`, `acres`, `county_fips_raw`, `common_name`, `plants_symbol`, `listed_symbol`, `last_seen`

</details>

### wildlife_health_events

39,827 rows. One row is one wildlife event by county. Years 201 to 2026.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `event_id`, `country`, `state_name`, `period`, `end_date`, `frequency`, `value`, `unit`, `series`, `species`, `species_class`, `species_order`, `captive`, `population_count`, `sick_count`, `dead_count`, `sick_count_estimated`, `dead_count_estimated`, `species_diagnoses`, `event_diagnoses`, `event_type`, `event_status`, `record_complete`, `event_affected_count`, `event_start`, `last_seen`

</details>

## Prices

### auction_reports

30,008 rows. One row is one sale line at a livestock market. Latest report per market only, not a history.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `city`, `state`, `source_name`, `source_url`, `report_level`, `report_slug`, `report_key`, `report_title`, `report_date`, `report_start_date`, `receipts`, `receipts_unit`, `section`, `class`, `price_unit`, `quality`, `delivery`, `age`, `preg_stage`, `head`, `weight_range`, `weight_min_lb`, `weight_max_lb`, `avg_weight_lb`, `price_min`, `price_max`, `price_avg`, `note`, `bale_type`, `quantity`, `last_seen`

</details>

### dairy_egg_poultry_prices

230,895 rows. One row is one report line and date. Years 1970 to 2026. Filter report_id and section first.

<details><summary>Columns</summary>

`part`, `source_id`, `source_name`, `source_url`, `report_id`, `section`, `week_ending_date`, `period`, `frequency`, `series`, `value`, `pool_order_name`, `pool_order_no`, `reporting_area`, `marketingarea`, `citystate`, `unit`, `data_source`, `category`, `commodity`, `form`, `data_year`, `price_per_cup_equivalent`, `geography`, `time_label`, `last_seen`

</details>

### ers_food_expenditures

81,084 rows. One row is one place, year and spending type. Years 1869 to 2026.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `geo_name`, `period`, `frequency`, `series`, `value`, `unit`, `table_name`, `last_seen`

</details>

### ers_food_price_outlook

69,776 rows. One row is one food category and year. Years 1974 to 2025. Has forecasts and successive versions.

<details><summary>Columns</summary>

`part`, `source_id`, `source_name`, `source_url`, `consumer_price_index_item`, `year`, `percent_change`, `series`, `period`, `frequency`, `value`, `top_level`, `aggregate`, `mid_level`, `low_level`, `disaggregate`, `attribute`, `unit`, `forecast_month`, `forecast_year`, `producer_price_index_item`, `last_seen`

</details>

### fertilizer_prices

1,158 rows. One row is one product, place and date. Years 1960 to 2026.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `period`, `frequency`, `value`, `unit`, `series`, `category`, `price_low`, `price_high`, `change`, `freight`, `delivery`, `period_note`, `table_title`, `last_seen`

</details>

### food_cpi_ppi

72,927 rows. One row is one price series and month. Years 1913 to 2026. The same series can appear in several parts: pick one part per series. Only the series taken straight from the BLS API are here.

<details><summary>Columns</summary>

`part`, `source_id`, `source_name`, `source_url`, `series`, `series_title`, `period`, `frequency`, `value`, `unit`, `seasonal`, `preliminary`, `area_code`, `item_code`, `area_name`, `item_name`, `group_code`, `group_name`, `industry_code`, `product_code`, `industry_name`, `product_name`, `last_seen`

</details>

### lmr_cattle_hogs_boxed_beef

2,028,844 rows. One row is one report line and date. Years 2001 to 2026. Many overlapping cuts: filter report_id and class first.

<details><summary>Columns</summary>

`part`, `source_id`, `source_name`, `source_url`, `report_id`, `section`, `class_description`, `selling_basis_description`, `grade_description`, `period`, `frequency`, `series`, `value`, `unit`, `source_description`, `purchase_type_code`, `for_date_begin`, `purchase_type`, `loineye_area`, `report_for_date`, `rp_date`, `primal_desc`, `last_seen`

</details>

### psd_supply_demand

2,097,742 rows. One row is one country, commodity, item and market year. Years 1960 to 2027. World balance sheets.

<details><summary>Columns</summary>

`part`, `source_id`, `source_name`, `source_url`, `period`, `frequency`, `value`, `unit`, `series`, `commodity`, `commodity_code`, `country`, `country_code`, `market_year`, `release_year`, `release_month`, `attribute_id`, `last_seen`

</details>

### report_calendar

1,006 rows. One row is one scheduled USDA report. Years 2026 to 2027.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `source_name`, `source_url`, `series`, `period`, `frequency`, `release_time_utc`, `agency`, `release_time_eastern`, `last_seen`

</details>

### wasde

974,171 rows. One row is one balance-sheet item, market year and report month. Years 2010 to 2026. Each month re-forecasts: pick the latest report for actuals.

<details><summary>Columns</summary>

`part`, `source_id`, `source_name`, `source_url`, `period`, `frequency`, `value`, `value_raw`, `unit`, `series`, `commodity`, `region`, `market_year`, `proj_est_flag`, `annual_quarter`, `report_title`, `reliability_projection`, `wasde_number`, `release_date`, `last_seen`

</details>

## Places

### bea_counties

3,085 rows. One row is one county in a BEA trade area. For rail flow regions.

<details><summary>Columns</summary>

`bea`, `bea_name`, `county`, `state`

</details>

## Trade and transport

### border_crossings_monthly

277,772 rows. One row is one border port, month and measure. Years 1996 to 2026. Vehicles, trains and people entering the US, 1996 on. Not tons or goods, and not exits.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `source_name`, `source_url`, `port_code`, `border`, `period`, `year`, `month`, `series`, `value`, `unit`, `last_seen`

</details>

### bridges

624,193 rows. One row is one public road bridge. 2025 inventory. For weight limits use open_status_code P (posted) or K (closed). Rating units depend on rating_method_code. Bridges of 20 feet or less are not listed.

Left out of this copy: `owner`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `county_code_raw`, `lat`, `lon`, `geo_precision`, `crosses`, `location`, `open_status_code`, `open_status`, `owner_code`, `road_class_code`, `road_class`, `year_built`, `year_rebuilt`, `daily_traffic`, `traffic_year`, `truck_pct`, `detour_km`, `length_m`, `roadway_width_m`, `rating_method_code`, `operating_rating`, `inventory_rating`, `posting_code`, `design_load_code`, `structure_kind_code`, `deck_condition`, `superstructure_condition`, `substructure_condition`, `culvert_condition`, `lowest_rating`, `condition`, `inspected`, `national_highway_system`, `last_seen`

</details>

### faf_flows

1,961,148 rows. One row is one origin, destination, commodity and year. Years 2017 to 2050. Modeled. States and zones overlap; years after 2024 are forecasts.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `period`, `frequency`, `series`, `value`, `unit`, `value_musd_2017`, `value_musd_current`, `ton_miles_million`, `forecast`, `origin_code`, `destination_code`, `origin`, `destination`, `dest_state`, `sctg2`, `commodity`, `trade_type`, `mode`, `foreign_origin`, `foreign_destination`, `foreign_in_mode`, `foreign_out_mode`, `distance_band`, `last_seen`

</details>

### fas_trade

78,191 rows. One row is one commodity, country, flow and period. Years 1935 to 2026. Calendar and fiscal years are mixed: check time_period.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `period`, `frequency`, `value`, `unit`, `commodity`, `country`, `flow`, `measure`, `level_of_processing`, `source_table`, `time_period`, `year`, `value_raw`, `update_version`, `notes`, `state_name`, `last_seen`

</details>

### freight_terminals

11,773 rows. One row is one freight terminal. Six lists in one: filter part (rail_truck, transload, liquid_bulk, pipeline, ship_rollon, air_truck). The same place can be in more than one list.

Left out of this copy: `operator`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `source_name`, `source_url`, `kind`, `airport`, `area_est`, `rail`, `truck`, `water`, `vegetable_oil`, `biofuel`, `chemicals`, `petroleum`, `capacity_barrels`, `nav_unit_id`, `geo_flag`, `pipeline`, `ethanol`, `biodiesel`, `distillate`, `equipment`, `access_road`, `railroads`, `mode_codes`, `last_seen`

</details>

### grain_transport

9,878,411 rows. One row is one line from a weekly transport table. Years 1983 to 2026. Many different tables in one: always filter part.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `date`, `week`, `month`, `year`, `lock`, `direction`, `type`, `barge_count`, `period`, `frequency`, `value`, `unit`, `countyear`, `recemonth`, `commodity`, `tons`, `river`, `first_date`, `number`, `quarter`, `river_lock`, `barges`, `tonnage`, `fertilizer_index`, `location`, `rate_month`, `rate`, `river_system_location`, `price_per_ton`, `ports`, `series`, `unloads`, `u_s_port_of_export`, `destination_country`, `mt`, `teu`, `region`, `diesel_price`, `cert_date`, `type_shipm`, `type_carrier`, `type_carrier_text`, `carrier_name`, `grain`, `grade`, `class`, `subclass`, `destination`, `port`, `ams_reg`, `fgis_reg`, `pounds`, `field_office`, `market_name`, `market_type`, `source`, `latitude`, `longitude`, `bid`, `contract_month`, `futures_price`, `basis`, `day`, `container_size`, `origin`, `submission_date`, `railroad`, `carloads`, `cars_not_moved_in_over_48`, `cars`, `fuel_surcharge`, `hours`, `company`, `month_bid_on`, `year_bid_on`, `near_month`, `train_type`, `year_month_bid_for`, `yearmonth`, `mileage`, `effective_date`, `tariff_car`, `tariff_ton`, `fuel_surcharge_mile`, `fuel_surcharge_car`, `tariff_fs_per_ton`, `rate_car`, `rate_gallon`, `rate_plus_fuel_surcharge`, `type_of_train`, `rr`, `tariff`, `item`, `o_d`, `minimum_cars`, `rule_11_requirement`, `ownership`, `tariff_per_car`, `tariff_per_ton`, `miles`, `fsc`, `tariff_plus_fsc_car`, `tariff_plus_fsc_ton`, `ton_mile`, `primary_class`, `origin_city`, `origin_state`, `destination_city`, `destination_state`, `route_mileage`, `min_number_of_cars`, `max_number_of_cars`, `car_ownership`, `rule_11_rate`, `gtr_table`, `maximum_load_pounds`, `car_volume_cubic_feet`, `tariff_per_bushel`, `tariff_per_metric_ton`, `tariff_per_short_ton`, `tariff_per_ton_mile`, `fsc_per_mile`, `fsc_per_car`, `tariff_fsc_per_car`, `tariff_fsc_per_bushel`, `tariff_fsc_per_metric_ton`, `tariff_fsc_per_short_ton`, `tariff_fsc_per_ton_mile`, `fsc_mile`, `tariff_mt`, `tariff_bushel`, `fsc_car`, `tariffplusfsc_car`, `tariffplusfsc_mt`, `tariffplusfsc_bushel`, `year_month`, `us_origin`, `us_railroad`, `number_of_cars`, `car_size`, `car_capacity`, `distance_to_us_border_miles`, `us_border_city`, `us_tariff_rate_per_car_usd`, `us_tariff_rate_per_ton_usd`, `us_tariff_rate_per_ton_mile`, `us_fuel_surcharge_per_car`, `us_rate_plus_fuel_surcharge`, `us_tariff_rate_fuel_surcharge`, `us_tariff_rate_plus_fuel_surcharge_per_bushel_usd_`, `us_tariff_rate_fuel_surcharge_1`, `od`, `fuel_surcharge_per_car`, `tariff_plus_fuel_surcharge_per_car`, `tariff_plus_fuel_surcharge_per_ton`, `revenue_per_ton_mile`, `yard`, `mph`, `measure`, `variable`, `subvariable`, `comparable_week_this_year`, `yearquarter`, `index`, `rate_mile_trukload`, `distance`, `weeklow`, `weekhigh`, `midpoint`, `rpm`, `availability`, `weekday`, `tuesday_week_ending`, `season`, `mode`, `district`, `tenkunits`, `last_seen`

</details>

### lock_performance

290,807 rows. One row is one lock and period. Years 1993 to 2026.

Left out of this copy: `owner1`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `status`, `source_name`, `source_url`, `period`, `frequency`, `level`, `waterway`, `lock`, `series`, `value`, `unit`, `lat`, `lon`, `river_code`, `lock_code`, `district`, `geo_precision`, `id`, `ndccode`, `region`, `rivercd`, `lockcd`, `chmbcd`, `nochmb`, `pmsdata`, `navstr`, `chambn`, `chb1`, `str1`, `pmsname`, `river`, `rivermi`, `bank`, `lift`, `length`, `chmbul`, `width`, `chmbuw`, `audpa`, `audpb`, `updpthms`, `lwdpthms`, `yearopen`, `gatetype`, `gate`, `chnlgth`, `chndptha`, `chndpthb`, `chnwdtha`, `chnwdthb`, `wwprjct`, `mooring`, `multi`, `division`, `maint1`, `oper1`, `town`, `county1`, `mooring_r`, `geo_flag`, `chamber`, `begin_local`, `end_local`, `begin_raw`, `end_raw`, `scheduled`, `traffic_stopped`, `reason`, `hardware_cycles`, `district_code`, `last_seen`

</details>

### rail_waybill_flows

773,701 rows. One row is one origin area, destination area, commodity, trade type and year. Years 1996 to 2024. All rail freight 1996 to 2024 from the federal waybill sample, already expanded to full traffic: sum tons or carloads. Areas are the 172 trade areas in bea_counties, plus Canadian provinces and Mexico. Around 35 to 50% of tons each year have origin or destination masked (blank): national totals are sound, flows between places are too low. Revenue is often disguised. Leave 2006 group 37 (transportation equipment) tons out. Grain is stcc 0113x, wheat 01137, corn 01132, soybeans 01144, flour 20411.

<details><summary>Columns</summary>

`part`, `source_id`, `source_name`, `source_url`, `year`, `origin_area`, `origin_name`, `destination_area`, `destination_name`, `stcc`, `commodity`, `commodity_group_code`, `commodity_group`, `trade_type`, `intermodal`, `sample_waybills`, `carloads`, `tons`, `revenue_usd`, `trailers_containers`, `mean_miles`, `last_seen`

</details>

### river_gauges

330 rows. One row is one gauge.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `source_name`, `source_url`, `station_code`, `agency`, `river`, `river_mile`, `gage_zero_ft`, `flood_stage_ft`, `listed_state`, `data_start`, `data_end`, `site_no`, `huc`, `datum_altitude_ft`, `datum`, `params`, `last_seen`

</details>

### river_stages

2,590,865 rows. One row is one gauge reading. Years 2006 to 2026. Zero points differ: compare a gauge only with itself.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `series_id`, `gauge_id`, `river`, `period`, `frequency`, `series`, `value`, `unit`, `reading_time`, `statistic_code`, `qualifiers`, `sensor`, `last_seen`

</details>

### road_condition_county

17,960 rows. One row is one county and road class, 2024. Years 2024. Add classes for a county total. Rows with no county (mostly California local roads) repeat miles already counted by county: leave them out of totals. Traffic, truck and roughness cover only the miles in the miles_with_ columns; local roads mostly have none.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `road_class`, `road_class_code`, `sections`, `miles`, `miles_with_traffic`, `daily_vehicle_miles`, `miles_with_truck_count`, `daily_combination_truck_miles`, `daily_single_unit_truck_miles`, `miles_with_roughness`, `rough_miles`, `freight_network_miles`, `mean_roughness_iri`, `miles_in_sections`, `miles_source`, `last_seen`

</details>

### water_docks

20,574 rows. One row is one dock, mile marker or other navigation point. Filter facility_type = 'Dock'. handles_grain and handles_fertilizer are read from descriptions.

Left out of this copy: `operators`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `source_name`, `source_url`, `facility_type`, `record_status`, `waterway`, `river_mile`, `bank`, `port`, `purpose`, `commodities`, `railway_note`, `handling`, `depth_min_ft`, `depth_max_ft`, `berthing_total_ft`, `handles_grain`, `handles_fertilizer`, `grain_ever_listed`, `geo_flag`, `last_seen`

</details>

### water_ports

150 rows. One row is one of the 150 largest ports, 2023. Years 2023. All cargo in short tons, no commodity split.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `source_name`, `source_url`, `year`, `rank`, `port_type`, `tons_total`, `tons_domestic`, `tons_foreign`, `tons_import`, `tons_export`, `last_seen`

</details>

### waterborne_commerce

303,281 rows. One row is one waterway, commodity and year. Years 1982 to 2023. 2018, 2019 and 2023 only.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `source_name`, `source_url`, `period`, `frequency`, `unit`, `type_proc`, `port`, `port_name`, `wtwy`, `wtwy_name`, `pms_comm`, `pms_name`, `value`, `waterwaycode`, `waterwayname`, `trafficcode`, `trafficname`, `commoditycode`, `commodityname`, `allo1code`, `in_out_thru`, `allo2code`, `up_down`, `completedyear`, `ton_miles`, `series`, `sheet`, `origin`, `origin_name`, `destination`, `destination_name`, `commodity_code`, `commodity`, `source_file`, `regioncode`, `regionname`, `last_seen`

</details>

### waterway_link_tonnage

2,824 rows. One row is one river or canal segment, 2023. Years 2023. Tons passing each way by cargo group. Never add segments: the same barge crosses many.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `source_name`, `source_url`, `link_number`, `year`, `tons_coal_upbound`, `tons_coal_downbound`, `tons_petroleum_upbound`, `tons_petroleum_downbound`, `tons_chemicals_and_fertilizer_upbound`, `tons_chemicals_and_fertilizer_downbound`, `tons_crude_materials_upbound`, `tons_crude_materials_downbound`, `tons_manufactured_upbound`, `tons_manufactured_downbound`, `tons_farm_products_upbound`, `tons_farm_products_downbound`, `tons_machinery_upbound`, `tons_machinery_downbound`, `tons_waste_upbound`, `tons_waste_downbound`, `tons_unknown_upbound`, `tons_unknown_downbound`, `tons_total_upbound`, `tons_total_downbound`, `geometry`, `last_seen`

</details>

### waterways

1,533 rows. One row is one waterway link. 2022.

<details><summary>Columns</summary>

`link`, `name`, `waterway_class`, `total_up_tons`, `total_down_tons`, `farm_up_tons`, `farm_down_tons`, `geometry`

</details>

## Crops, livestock and farms

### census_ag_county

7,416,658 rows. One row is one county, year, item and category. Years 2017 to 2022. 7.4M rows. For plain totals filter domain='TOTAL'. Filter the exact item text. value is null when suppressed='D'. 2017 and 2022.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `reference_period`, `sector`, `commodity`, `class`, `statistic`, `unit`, `item`, `domain`, `domain_category`, `value`, `suppressed`, `cv_pct`, `ag_district`, `load_time`, `last_seen`

</details>

### census_ag_state

5,578,699 rows. One row is one state (or US), year, item and category. Years 2017 to 2022. Same rules. The US row is state='US'; don't sum it with the states.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `year`, `reference_period`, `sector`, `commodity`, `class`, `statistic`, `unit`, `item`, `domain`, `domain_category`, `value`, `suppressed`, `cv_pct`, `load_time`, `last_seen`

</details>

### crop_progress_state

657,075 rows. One row is one state, week and progress or condition figure. Years 1979 to 2027. Six crops, weekly. measure is PROGRESS or CONDITION and unit names the stage or rating (PCT EXCELLENT). Condition starts in 1986. Filter crop_class for wheat.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `state_fips`, `year`, `week_ending`, `week`, `frequency`, `commodity`, `crop_class`, `production_practice`, `utilization_practice`, `measure`, `unit`, `series`, `value`, `load_time`, `last_seen`

</details>

### ers_arms

208,013 rows. One row is one farm type, item and year. Years 2025. National averages from a survey.

<details><summary>Columns</summary>

`part`, `source_id`, `source_name`, `source_url`, `period`, `frequency`, `year`, `geography`, `report`, `farm_type`, `category`, `category_value`, `category2`, `category2_value`, `series`, `variable`, `variable_group`, `variable_level`, `value`, `median`, `unit`, `statistic`, `rse`, `unreliable_estimate`, `variable_is_invalid`, `publication_date`, `last_seen`

</details>

### ers_costs_returns

74,120 rows. One row is one cost item, commodity, region and year. Years 1995 to 2027. Regions, not counties. Base years change.

<details><summary>Columns</summary>

`part`, `source_id`, `source_name`, `source_url`, `commodity`, `category`, `item`, `size`, `region`, `country`, `survey_base_year`, `period`, `frequency`, `value`, `unit`, `year_label`, `last_seen`

</details>

### ers_farm_income

468,215 rows. One row is one state, year and income item. Years 1910 to 2026. Includes forecasts (is_forecast). gdp_deflator here is the inflation index used across the project.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `period`, `frequency`, `year`, `geography`, `geo_level`, `series`, `variable`, `variable_part1`, `variable_part2`, `value`, `unit`, `gdp_deflator`, `is_forecast`, `publication`, `last_seen`

</details>

### fsa_arc_county_yields

222,234 rows. One row is one county, crop, program year and yield type. Years 2014 to 2026. Pick one yield_type: All, Irrigated or Nonirrigated. A few counties are split into sub-areas. 2026 has benchmarks only.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `program_year`, `county_match`, `fsa_state_code`, `fsa_county_code`, `fsa_state_name`, `fsa_county_name`, `sub_county`, `crop`, `unit`, `yield_type`, `benchmark_yield`, `benchmark_price`, `benchmark_revenue`, `guarantee_revenue`, `max_payment_rate`, `actual_yield`, `national_price`, `actual_revenue`, `formula_payment_rate`, `payment_rate`, `history_year_1`, `history_yield_1`, `history_year_2`, `history_yield_2`, `history_year_3`, `history_yield_3`, `history_year_4`, `history_yield_4`, `history_year_5`, `history_yield_5`, `source_file`, `year_incomplete`, `last_seen`

</details>

### fsa_base_acres_county

408,497 rows. One row is one county, crop, program year and program. Years 2014 to 2025. Pick one program: ARCCO, PLC, all_enrolled and total_base overlap, so never add them. total_base skips 2016 to 2018, 2020, 2024 and 2025.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `county_match`, `fsa_state_code`, `fsa_county_code`, `fsa_state_name`, `fsa_county_name`, `program_year`, `program`, `crop`, `crop_type`, `base_acres`, `plc_payment_yield`, `yield_unit`, `last_seen`

</details>

### fsa_crop_acreage_county

3,210,149 rows. One row is one county, crop, type, use and irrigation practice per year. Years 2009 to 2026. Acres farmers reported, 2009 on: sum over types and uses. Best source for prevented and failed acres. The same land can be reported twice in a year (cover crops, double crops). 2026 is unfinished, and moves grass, CRP and fallow to not_planted_acres. No irrigation split in 2009 and 2010.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `year`, `county_match`, `fsa_state_code`, `fsa_county_code`, `fsa_state_name`, `fsa_county_name`, `crop_code`, `crop`, `crop_type`, `crop_type_code`, `intended_use`, `irrigation_practice`, `planted_acres`, `volunteer_acres`, `failed_acres`, `prevented_acres`, `not_planted_acres`, `planted_and_failed_acres`, `release_date`, `release_label`, `year_incomplete`, `last_seen`

</details>

### irrigated_crop_insurance_county

597,180 rows. One row is one county, crop and water practice per year. Years 1999 to 2027. Insured acres only, 1999 on. water is irrigated, non_irrigated or not_stated. not_stated is mostly rainfall-index pasture: leave it out of an irrigated share. 2026 and 2027 are unfinished. County 999 has a null county_fips.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `state_fips`, `commodity_code`, `commodity`, `water`, `acres`, `liability`, `premium`, `indemnity`, `loss_ratio`, `year_incomplete`, `last_seen`

</details>

### nass_crops_county

847,735 rows. One row is one county, year and crop item. Years 2006 to 2026. Filter domain='TOTAL' and reference_period='YEAR'. Other periods are forecasts or prices for part of a season.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `reference_period`, `sector`, `commodity`, `class`, `statistic`, `unit`, `item`, `domain`, `domain_category`, `value`, `suppressed`, `cv_pct`, `ag_district`, `load_time`, `last_seen`

</details>

### nass_livestock_county

200,678 rows. One row is one county, year and livestock item. Years 2006 to 2026. Filter domain='TOTAL'. Milk cows and hogs cover few counties after 2010.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `reference_period`, `sector`, `commodity`, `class`, `statistic`, `unit`, `item`, `domain`, `domain_category`, `value`, `suppressed`, `cv_pct`, `ag_district`, `load_time`, `last_seen`

</details>

### nass_state

4,921,063 rows. One row is one state (or US), period and item. Years 2007 to 2027. Mixes monthly, weekly and yearly rows: filter reference_period. US is state='US'.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county_fips`, `source_name`, `source_url`, `year`, `reference_period`, `sector`, `commodity`, `class`, `statistic`, `unit`, `item`, `domain`, `domain_category`, `value`, `suppressed`, `cv_pct`, `load_time`, `week_ending`, `value_text`, `last_seen`

</details>

### nass_state_stocks

40,101 rows. One row is one state, quarter and grain. Years 2016 to 2026. Stock levels: never sum across quarters.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `year`, `reference_period`, `sector`, `commodity`, `class`, `statistic`, `unit`, `item`, `domain`, `domain_category`, `value`, `suppressed`, `cv_pct`, `load_time`, `last_seen`

</details>

### pesticide_use_county

9,277,428 rows. One row is one county, compound and year. Years 1992 to 2018. USGS model, 1992 to 2018, kg of active ingredient. low_kg and high_kg are two versions of one figure: use one, never add. No row is not zero use. Never sum all compounds: from 2016 METOLACHLOR & METOLACHLOR-S and DIMETHENAMID & DIMETHENAMID-P repeat their parts. low_kg is null in a third of rows and is above high_kg in about 1%, as published. Match on upper(compound). Check preliminary, california_included and seed_treatments_included before comparing years.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `compound`, `low_kg`, `high_kg`, `preliminary`, `california_included`, `seed_treatments_included`, `last_seen`

</details>

## Water, weather and runoff

### climate_county_monthly

2,897,606 rows. One row is one county and month. Years 1950 to 2026. 1950 on; recent months are preliminary.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `frequency`, `unit`, `precip_in`, `tavg_f`, `tmax_f`, `tmin_f`, `fips_note`, `last_seen`

</details>

### climate_county_normals

37,704 rows. One row is one county, month and 30-year period. Years 1991.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `month`, `frequency`, `unit`, `normal_period`, `years`, `precip_in`, `tavg_f`, `tmax_f`, `tmin_f`, `last_seen`

</details>

### drought_county_weekly

4,533,354 rows. One row is one county and week. Years 2000 to 2026. d0 to d4 are separate shares of area, not cumulative: severe or worse is d2+d3+d4. dsci runs 0 to 500.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `frequency`, `unit`, `none`, `d0`, `d1`, `d2`, `d3`, `d4`, `dsci`, `valid_start`, `valid_end`, `last_seen`

</details>

### drought_state_weekly

73,164 rows. One row is one state and week. Years 2000 to 2026. Same rule.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `source_name`, `source_url`, `period`, `frequency`, `unit`, `none`, `d0`, `d1`, `d2`, `d3`, `d4`, `dsci`, `valid_start`, `valid_end`, `last_seen`

</details>

### groundwater_levels

3,600 rows. One row is one USGS well with 5- and 10-year change. Active sites only.

Left out of this copy: `name`.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `national_aquifer`, `parameter_code`, `measure`, `unit`, `vertical_datum`, `latest_date`, `latest_value`, `latest_approval`, `latest_qualifier`, `date_5y`, `value_5y`, `change_5y_ft`, `date_10y`, `value_10y`, `change_10y_ft`, `last_seen`

</details>

### nutrient_monitoring

546,114 rows. One row is one county, nutrient, water type and year. Years 1900 to 2026. Samples go where problems are suspected: not a fair average of a county.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `series`, `fraction`, `water_type`, `period`, `frequency`, `value`, `unit`, `median`, `p90`, `sample_count`, `nondetect_count`, `station_count`, `last_seen`

</details>

### nutrient_stations

588,239 rows. One row is one monitoring station.

Left out of this copy: `name`.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `source_name`, `source_url`, `station_type`, `water_type`, `huc8`, `organization`, `provider`, `first_sample_date`, `last_sample_date`, `result_count`, `nondetect_count`, `nitrate_count`, `nitrate_nitrite_count`, `total_nitrogen_count`, `phosphorus_count`, `geo_flag`, `last_seen`

</details>

### storm_events

2,077,294 rows. One row is one storm report. Years 1950 to 2026. 1950 on, but only tornado, wind and hail before 1996. Winter storms, drought, heat and most freezes are filed by forecast zone (cz_type Z) and have no county_fips: use storm_events_zone_counties. Damage is a rough estimate in dollars of the day.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `event_id`, `episode_id`, `year`, `begin_date`, `begin_time`, `end_date`, `timezone`, `event_type`, `state_name`, `noaa_state_fips`, `cz_type`, `cz_code`, `cz_name`, `zone_code`, `county_name_matches`, `magnitude`, `magnitude_type`, `tor_f_scale`, `deaths`, `deaths_direct`, `deaths_indirect`, `injuries`, `injuries_direct`, `injuries_indirect`, `damage_property_usd`, `damage_crops_usd`, `damage_property_raw`, `damage_crops_raw`, `begin_lat`, `begin_lon`, `last_seen`

</details>

### storm_events_zone_counties

748,579 rows. One row is one zone storm report matched to one county it touches. Years 1996 to 2026. Inferred from today's zone map. An event repeats once per county: never add up damage or deaths. Join to storm_events on event_id.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `event_id`, `year`, `begin_date`, `event_type`, `zone_code`, `zone_name`, `counties_in_zone`, `last_seen`

</details>

### usgs_streamflow_monthly

4,687,167 rows. One row is one gauge and month. Years 1873 to 2026.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `gauge_id`, `site_no`, `gauge_lat`, `gauge_lon`, `huc`, `period`, `frequency`, `series`, `value`, `unit`, `ts_id`, `last_seen`

</details>

### usgs_wells

8,729 rows. One row is one USGS well.

Left out of this copy: `name`.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `agency_code`, `site_number`, `site_type`, `national_aquifer_code`, `national_aquifer`, `aquifer_code`, `aquifer`, `aquifer_type_code`, `well_depth_ft`, `hole_depth_ft`, `completion_date`, `land_surface_altitude_ft`, `altitude_datum`, `huc`, `gw_level_begin`, `gw_level_end`, `gw_level_count`, `timeseries_begin`, `timeseries_end`, `ngwmn_member`, `ngwmn_wl_network`, `ngwmn_qw_network`, `last_seen`

</details>

### weather_county_daily_season

146,029 rows. One row is one county and year, from daily weather. Years 1980 to 2026. Growing degree days, hot days, freezes, dry spells and heavy rain, 1980 on. County averages, so extremes read low. Lower 48. A null freeze date means no freeze that half year.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `gdd_base50f_cap86f_apr_sep_degf_days`, `gdd_base32f_oct_jun_degf_days`, `days_tmax_ge_86f_apr_sep`, `days_tmax_ge_95f_apr_sep`, `days_tmax_ge_100f_apr_sep`, `longest_run_tmax_ge_95f_apr_sep_days`, `nights_tmin_ge_70f_jul_aug`, `days_tmin_le_32f_calendar_year`, `days_tmin_le_0f_oct_jun`, `longest_dry_run_apr_sep_days`, `days_prcp_ge_1in_apr_sep`, `days_prcp_ge_2in_apr_sep`, `max_1day_prcp_apr_sep_in`, `last_spring_freeze_date`, `first_fall_freeze_date`, `frost_free_days`, `days_used_calendar_year`, `days_used_apr_sep`, `days_used_oct_jun`, `data_through`, `noaa_code`, `fips_note`, `last_seen`

</details>

### weather_county_growing_months

1,752,348 rows. One row is one county and month, from daily weather. Years 1980 to 2026. Counts of hot, freezing and heavy rain days, 1980 on. Lower 48. Unfinished months are null.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `period`, `year`, `month`, `days_tmax_ge_86f`, `days_tmax_ge_95f`, `days_tmax_ge_100f`, `days_tmin_ge_70f`, `days_tmin_le_32f`, `days_tmin_le_0f`, `days_prcp_ge_1in`, `days_prcp_ge_2in`, `max_1day_prcp_in`, `days_used`, `fips_note`, `last_seen`

</details>

### weather_county_wheat_season

129,438 rows. One row is one county and winter wheat harvest year. Years 1981 to 2027. Rain, freeze and heat by growth stage, 1981 on, 37 wheat states. Stage dates are estimates: the state's reported date, spread across counties by warmth. planted_date_est is the state date, not the county's. Basis "usual" means no report that year. Freeze counts use county averages, so they miss local freezes. Rows exist even where little wheat grows: join to wheat acres. The latest year holds fall measures only. Explains a small part of yield by itself.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `year`, `planted_date_est`, `planted_date_basis`, `prcp_12mo_before_planting_in`, `prcp_60d_before_planting_in`, `prcp_45d_after_planting_in`, `days_tmin_le_0f_dec_feb`, `coldest_night_dec_feb_f`, `gdd_base32f_planting_to_dec31_degf_days`, `headed_date_est`, `headed_date_basis`, `prcp_60d_before_heading_in`, `nights_tmin_le_24f_jointing`, `nights_tmin_le_28f_boot`, `nights_tmin_le_30f_heading`, `coldest_night_around_heading_f`, `prcp_grain_fill_in`, `mean_tmax_grain_fill_f`, `days_tmax_ge_86f_grain_fill`, `days_tmax_ge_95f_grain_fill`, `harvested_date_est`, `harvested_date_basis`, `prcp_harvest_in`, `days_prcp_ge_0_1in_harvest`, `prcp_planting_to_harvest_in`, `data_through`, `last_seen`

</details>

## Buyers, stores and suppliers

### colleges

6,072 rows. One row is one campus.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `enrollment_12month`, `sector_code`, `level_code`, `control_code`, `size_category_code`, `closed_date`, `website`, `data_year`, `geo_flag`, `last_seen`

</details>

### farm_to_school

11,262 rows. One row is one school food authority and year.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `source_name`, `source_url`, `sfa_id`, `school_year`, `num_schools`, `num_students`, `farm_to_school_q1`, `sfa_size`, `frpl`, `total_food_spend`, `total_food_spend_original`, `local_food_spend`, `local_food_spend_original`, `local_milk_spend`, `local_milk_spend_original`, `usda_foods_spend`, `usda_foods_spend_original`, `usda_foods_local_spend`, `usda_foods_local_spend_original`, `dod_fresh_spend`, `dod_fresh_spend_original`, `dod_fresh_local_spend`, `dod_fresh_local_spend_original`, `local_pct_from_producer`, `local_pct_from_producer_coop`, `local_pct_from_local_processor`, `local_pct_from_food_hub`, `local_pct_from_grocery`, `local_pct_from_garden`, `local_pct_from_produce_distributor`, `local_pct_from_broadline_distributor`, `local_pct_from_dod_fresh`, `local_pct_from_usda_foods`, `local_pct_from_other`, `geo_flag`, `last_seen`

</details>

### hospitals

7,033 rows. One row is one hospital.

Left out of this copy: `phone`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `subtype_code`, `control_code`, `beds`, `certified_beds`, `participation_date`, `cost_report_beds`, `cost_report_total_days`, `cost_report_fy_end`, `cost_report_facility_type`, `geo_flag`, `last_seen`

</details>

### military_installations

825 rows. One row is one site.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `feature_name`, `component`, `joint_base`, `country`, `geo_flag`, `last_seen`

</details>

### nursing_homes

14,696 rows. One row is one nursing home.

Left out of this copy: `phone`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `certified_beds`, `beds`, `control_type`, `chain`, `avg_daily_residents`, `avg_daily_residents_basis`, `cost_report_beds`, `cost_report_fy_end`, `last_seen`

</details>

### prisons

6,471 rows. One row is one prison or jail.

Left out of this copy: `phone`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `facility_type`, `population`, `capacity`, `security_level`, `website`, `source_date`, `validation_date`, `geo_flag`, `last_seen`

</details>

### school_districts

19,636 rows. One row is one district.

Left out of this copy: `phone`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `lea_type`, `grade_low`, `grade_high`, `school_year`, `enrollment`, `enrollment_basis`, `num_schools`, `teachers_fte`, `frl_total_sum_of_schools`, `geo_flag`, `last_seen`

</details>

### schools

102,178 rows. One row is one public school.

Left out of this copy: `phone`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `leaid`, `district`, `level`, `school_type`, `grade_low`, `grade_high`, `charter`, `virtual`, `locale`, `school_year`, `enrollment`, `frl_total`, `free_lunch`, `reduced_lunch`, `direct_cert`, `teachers_fte`, `geo_flag`, `last_seen`

</details>

### snap_retailers

246,590 rows. One row is one store authorized now.

Left out of this copy: `grantee_name`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `store_type`, `incentive_program`, `geo_flag`, `last_seen`

</details>

### snap_retailers_history

703,441 rows. One row is one store authorization, with start and end dates. Use dates to rebuild any year since 2005.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `store_type`, `authorization_date`, `end_date`, `record_id`, `geo_flag`, `last_seen`

</details>

### vet_shortage_areas

255 rows. One row is one federal shortage area.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `state`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `shortage_id`, `state_name`, `must_serve`, `shortage_type`, `vmlrp_status`, `vsgp_status`, `fiscal_year`, `may_serve`, `location_center`, `priority`, `percent_fte`, `species`, `last_seen`

</details>

## Rules, seed and knowledge

### federal_register_ag

8,517 rows. One row is one Federal Register document. Years 2015 to 2026.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `source_name`, `source_url`, `document_number`, `period`, `publication_date`, `frequency`, `type`, `title`, `abstract`, `action`, `agencies`, `matched_agencies`, `topic`, `effective_on`, `comments_close_on`, `docket_ids`, `cfr_references`, `rin`, `significant`, `pdf_url`, `last_seen`

</details>

### pvp_certificates

18,361 rows. One row is one plant variety certificate.

Left out of this copy: `owner`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `status`, `source_name`, `source_url`, `application_number`, `variety`, `experimental_name`, `scientific_name`, `crop`, `application_date`, `certified_seed_only`, `status_date`, `issued_date`, `years_protected`, `certificate_issued`, `last_seen`

</details>

## Mills, plants and processing

### food_facility_compliance

23,985 rows. One row is one food plant with EPA permits.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `matched_naics`, `naics_codes`, `sic_codes`, `compliance_status`, `snc_flag`, `programs_with_snc`, `history_3yr`, `npdes_ids`, `air_ids`, `rcra_ids`, `dfr_url`, `inspection_count`, `informal_enforcement_count`, `formal_enforcement_count`, `total_penalties_usd`, `penalty_count`, `last_penalty_usd`, `quarters_in_noncompliance`, `caa_evaluation_count`, `caa_formal_actions`, `caa_penalties_usd`, `caa_qtrs_nc`, `cwa_inspection_count`, `cwa_formal_actions`, `cwa_penalties_usd`, `cwa_qtrs_nc`, `cwa_effluent_exceedances_13qtr`, `rcra_inspection_count`, `rcra_formal_actions`, `rcra_penalties_usd`, `rcra_qtrs_nc`, `tri_releases_transfers_lb`, `last_inspection_date`, `last_informal_action_date`, `last_formal_action_date`, `last_penalty_date`, `geo_flag`, `last_seen`

</details>

### food_recalls

29,717 rows. One row is one recalled product. Years 2012 to 2026. One event has many rows: count distinct event_id. FDA only.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `city`, `state`, `status`, `source_name`, `source_url`, `recall_number`, `event_id`, `address`, `address_2`, `zip`, `country`, `classification`, `product_type`, `period`, `frequency`, `recall_initiation_date`, `center_classification_date`, `report_date`, `termination_date`, `product_description`, `reason`, `distribution_pattern`, `quantity_published`, `code_info`, `more_code_info`, `voluntary_mandated`, `initial_firm_notification`, `reason_group`, `reason_groups_all`, `flour_grain`, `last_seen`

</details>

### food_waste_estimates

22,763 rows. One row is one sector estimate. Years 1960 to 2024. Modeled ranges.

<details><summary>Columns</summary>

`part`, `source_id`, `state`, `county`, `county_fips`, `source_name`, `source_url`, `series`, `sector`, `period`, `frequency`, `value`, `value_low`, `value_high`, `unit`, `facility_count`, `facilities_with_estimate`, `pathway`, `geography`, `report_table`, `last_seen`

</details>

### fsis_establishments

7,260 rows. One row is one federal meat, poultry or egg establishment. Includes warehouses and importers.

Left out of this copy: `duns_number`.

<details><summary>Columns</summary>

`part`, `source_id`, `name`, `address`, `city`, `state`, `zip`, `county`, `county_fips`, `lat`, `lon`, `geo_precision`, `status`, `source_name`, `source_url`, `establishment_id`, `establishment_number`, `fips_source`, `grant_date`, `activities`, `dbas`, `fsis_district`, `fsis_circuit`, `size_class`, `last_seen`

</details>
