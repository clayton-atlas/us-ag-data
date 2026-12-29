# Sources

Every row in `tables/` also carries its own `source_name` and `source_url`.

## Credits these sources ask for

- **Drought.** The U.S. Drought Monitor is jointly produced by the National Drought Mitigation Center at the University of Nebraska-Lincoln, the U.S. Department of Agriculture, the National Oceanic and Atmospheric Administration and NASA. Data courtesy of NDMC, via https://droughtmonitor.unl.edu.
- **Irrigated acres.** LANID-US, Xie and Lark, CC BY 4.0. https://doi.org/10.5281/zenodo.5548555. Summed to counties.
- **Food recalls.** openFDA. FDA does not endorse this copy, and it should not be used to make decisions about medical care or food safety.

## Tables

| Table | Source |
| --- | --- |
| `aewr` | [DOL OFLC AEWR workbook (flag.dol.gov)](https://flag.dol.gov/sites/default/files/2025-11/DOL-OFLC_2025-2026_AEWRs_FINAL.xlsx); [Federal Register: DOL ETA AEWR notice](https://www.federalregister.gov/documents/1994/02/04/94-2545/labor-certification-process-for-the-temporary-employment-of-aliens-in-agriculture-and-logging-in-the) |
| `afida_foreign_land` | [USDA FSA AFIDA detailed holdings data (summed by county/state and country)](https://www.fsa.usda.gov/sites/default/files/2024-12/AFIDA%20YR2022%20Holdings%20Data.xlsx) |
| `ag_banks` | [FDIC BankFind financials and institutions](https://api.fdic.gov/banks/financials) |
| `ag_banks_totals` | [FDIC BankFind financials (all insured institutions, summed by report date)](https://api.fdic.gov/banks/financials) |
| `animal_disease_events` | [USDA APHIS](https://publicdashboards.dl.usda.gov/t/MRP_PUB/views/NewWorldScrewwormPublicReporting_17805168329840/SummaryDashboard) |
| `auction_reports` | [USDA AMS Market News auction reports](https://www.ams.usda.gov/mnreports/ams_1234.pdf) |
| `bea_counties` | Built from the other tables here |
| `blm_allotments` | [BLM National Grazing Allotment Polygons](https://gis.blm.gov/arcgis/rest/services/range/BLM_Natl_Grazing_Allotment/MapServer/12) |
| `border_crossings_monthly` | [Bureau of Transportation Statistics, Border Crossing Entry Data](https://data.bts.gov/d/keg4-3bc2) |
| `bridges` | [Federal Highway Administration, National Bridge Inventory (via BTS National Transportation Atlas)](https://geodata.bts.gov/datasets/national-bridge-inventory) |
| `building_permits_county` | [US Census Bureau Building Permits Survey](https://www2.census.gov/econ/bps/County/) |
| `business_dynamics_county` | [US Census Bureau Business Dynamics Statistics](https://www.census.gov/data/datasets/time-series/econ/bds/bds-datasets.html) |
| `census_ag_county` | [USDA NASS Quick Stats bulk file](https://www.nass.usda.gov/sites/default/files/datasets/qs.census2017.txt.gz) |
| `census_ag_state` | [USDA NASS Quick Stats bulk file](https://www.nass.usda.gov/sites/default/files/datasets/qs.census2017.txt.gz) |
| `climate_county_monthly` | [NOAA NCEI nClimDiv county data](https://www.ncei.noaa.gov/pub/data/cirs/climdiv/) |
| `climate_county_normals` | [NOAA NCEI nClimDiv county data](https://www.ncei.noaa.gov/pub/data/cirs/climdiv/) |
| `colleges` | [NCES IPEDS HD2024 + EFFY2024](https://nces.ed.gov/ipeds/datacenter/data/HD2024.zip) |
| `county_business_patterns` | [US Census Bureau County Business Patterns](https://www.census.gov/programs-surveys/cbp/data/datasets.html) |
| `crop_progress_state` | [USDA NASS Quick Stats (connector)](https://quickstats.nass.usda.gov/) |
| `cropland_county` | [USDA NASS Cropland Data Layer county pixel counts](https://www.nass.usda.gov/sites/default/files/Research_and_Science/Cropland/docs/County_Pixel_Count.zip) |
| `crp_enrollment_county` | [USDA FSA CRP History by County 1986-2025](https://www.fsa.usda.gov/sites/default/files/2026-05/CRPHistoryCounty86-25.xlsx); [USDA FSA CRP Practices by County, September 2025](https://www.fsa.usda.gov/sites/default/files/2025-12/CRPPracticesbyCountySEP25.xlsx); [USDA FSA CRP Monthly Summary, October 2026](https://www.fsa.usda.gov/sites/default/files/2026-11/CRPMonthlyOctober2026WithPageNumbers.pdf) |
| `crp_expirations` | [USDA FSA CRP expirations by county (EXPIRECOUNTY.xlsx, created January 2021)](https://www.fsa.usda.gov/sites/default/files/documents/EXPIRECOUNTY.xlsx); [USDA FSA CRP Monthly Summary, October 2026 (expirations by year)](https://www.fsa.usda.gov/sites/default/files/2026-11/CRPMonthlyOctober2026WithPageNumbers.pdf); [USDA FSA CRP Expirations by Signup Type and Year](https://www.fsa.usda.gov/sites/default/files/2026-05/CRPExpirationsbySignupTypeandYear.xlsx) |
| `dairy_egg_poultry_prices` | [USDA AMS Dairy Market News (datamart)](https://mpr.datamart.ams.usda.gov/services/v1.1/reports/2989); [USDA ERS](https://www.ers.usda.gov/media/5020/choice-beef-values-and-spreads-and-the-all-fresh-retail-value.csv) |
| `disaster_declarations` | [OpenFEMA Disaster Declarations Summaries v2](https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries) |
| `drought_county_weekly` | [U.S. Drought Monitor (NDMC/USDA/NOAA) data services](https://usdmdataservices.unl.edu/api/CountyStatistics/) |
| `drought_state_weekly` | [U.S. Drought Monitor (NDMC/USDA/NOAA) data services](https://usdmdataservices.unl.edu/api/StateStatistics/) |
| `ers_arms` | [USDA ERS / NASS Agricultural Resource Management Survey (bulk file)](https://www.ers.usda.gov/media/7102/2025-arms.zip) |
| `ers_costs_returns` | [USDA ERS Commodity Costs and Returns](https://www.ers.usda.gov/media/4923/cost-of-production-forecasts-for-major-us-field-crops-2026f-2027f.csv) |
| `ers_county_codes` | [USDA Economic Research Service](https://www.ers.usda.gov/media/5768/2023-rural-urban-continuum-codes.csv) |
| `ers_farm_income` | [USDA ERS Farm Income and Wealth Statistics](https://www.ers.usda.gov/media/30472/december-2-2026-release.zip) |
| `ers_food_expenditures` | [USDA ERS Food Expenditure Series](https://www.ers.usda.gov/media/5172/nominal-food-expenditures-with-taxes-and-tips-from-previously-published-estimates.csv) |
| `ers_food_price_outlook` | [USDA ERS Food Price Outlook](https://www.ers.usda.gov/media/6456/consumer-price-index-cpi-forecasts-previously-published-estimates.csv) |
| `faf_flows` | [FAF5.7.1 state database (BTS/FHWA/ORNL)](https://faf.ornl.gov/faf5/); [FAF5.7.1 zone database (BTS/FHWA/ORNL)](https://faf.ornl.gov/faf5/) |
| `farm_bankruptcies` | [Administrative Office of the U.S. Courts, Table F-2](https://www.uscourts.gov/statistics-reports/caseload-statistics-data-tables) |
| `farm_credit_institutions` | [Farm Credit Administration call report data](https://www.fca.gov/template-fca/bank/2015December.zip) |
| `farm_program_spending` | [USAspending.gov award data archive (USDA assistance prime transactions)](https://files.usaspending.gov/award_data_archive/) |
| `farm_to_school` | [USDA Farm to School Census 2023 (public-use file)](https://agdatacommons.nal.usda.gov/articles/dataset/2023_Farm_to_School_Census/27190365) |
| `fas_trade` | [USDA ERS FATUS (U.S. Census Bureau trade data)](https://www.ers.usda.gov/media/5029/csv-comma-separated-values-format-of-all-data.csv) |
| `federal_food_contracts` | [USAspending.gov custom award download (contract transactions), PSC group 89](https://www.usaspending.gov/award/CONT_AWD_0001_9700_FA470417A0010_9700/) |
| `federal_register_ag` | [Federal Register API v1](https://www.federalregister.gov/documents/2015/01/02/2014-30530/marketing-assistance-loans-loan-deficiency-payments-and-sugar-loans) |
| `fertilizer_prices` | [USDA ERS Fertilizer Use and Price](https://www.ers.usda.gov/media/5291/all-fertilizer-use-and-price-tables-in-a-single-workbook.xls); [USDA AMS Illinois Production Cost Report](https://www.ams.usda.gov/mnreports/ams_3195.pdf) |
| `food_access_atlas` | [USDA ERS Food Access Research Atlas](https://www.ers.usda.gov/media/29395/2025-snap-authorized-retailer-access-map-sram-data.zip) |
| `food_cpi_ppi` | [BLS Public Data API v1](https://api.bls.gov/publicAPI/v1/timeseries/data/) |
| `food_environment_atlas` | [USDA ERS Food Environment Atlas](https://www.ers.usda.gov/media/5570/food-environment-atlas-csv-files.zip) |
| `food_facility_compliance` | [EPA ECHO Exporter](https://echo.epa.gov/files/echodownloads/echo_exporter.zip) |
| `food_recalls` | [openFDA food enforcement reports (FDA Recall Enterprise System)](https://download.open.fda.gov/food/enforcement/food-enforcement-0001-of-0001.json.zip) |
| `food_security_state` | [USDA ERS (CPS Food Security Supplement)](https://www.ers.usda.gov/topics/food-nutrition-assistance/food-security-in-the-us/key-statistics-graphics) |
| `food_waste_estimates` | [EPA Excess Food Opportunities Map 3.1 (aggregated)](https://www.arcgis.com/sharing/rest/content/items/62103e6a6f004217b9ee49fdfd1c2615/data); [EPA 2019 Wasted Food Report](https://www.epa.gov/system/files/documents/2024-04/2019-wasted-food-report_508_opt_ec_4.23correction.pdf); [EPA Facts and Figures: Food material-specific data](https://www.epa.gov/facts-and-figures-about-materials-waste-and-recycling/food-material-specific-data) |
| `freight_terminals` | [US Army Engineer Research and Development Center, US Freight Transload Facilities (hosted by US DOT)](https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/ERDC_US_Freight_Transload_Facilities/FeatureServer); [Bureau of Transportation Statistics, National Transportation Atlas Database](https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Intermodal_Freight_Facilities_Air_to_Truck/FeatureServer) |
| `fsa_arc_county_yields` | [USDA FSA ARC-CO county yields, revenues and payment rates](https://www.fsa.usda.gov/documents/arcco-2022-0131) |
| `fsa_base_acres_county` | [USDA FSA ARC/PLC base acres and PLC yields](https://www.fsa.usda.gov/documents/2024-enrolled-base-county-crop-program-20250106) |
| `fsa_crop_acreage_county` | [USDA FSA Crop Acreage Data (FOIA electronic reading room)](https://www.fsa.usda.gov/documents/FnNg0ix5oKdi) |
| `fsa_farm_loans` | [USDA Farm Service Agency, Farm Loan Program obligation reports](https://www.fsa.usda.gov/tools/informational/reports/farm-loan-programs) |
| `fsa_payments_county` | [USDA FSA payment files (FOIA electronic reading room)](https://www.fsa.usda.gov/tools/informational/freedom-information-act-foia/electronic-reading-room/frequently-requested/payment-files) |
| `fsis_establishments` | [USDA FSIS MPI Directory by Establishment Name](https://www.fsis.usda.gov/sites/default/files/media_file/documents/MPI_Directory_by_Establishment_Name.csv) |
| `grain_transport` | [USDA AMS AgTransport: Refrigerated Truck Volumes](https://agtransport.usda.gov/d/rfpn-7etz); [USDA AMS AgTransport: Monthly Rail Grain Tariff Rates to the Mexico Border](https://agtransport.usda.gov/d/rzdk-2e87); [USDA AMS AgTransport: STB Railroad Service Metrics](https://agtransport.usda.gov/d/axkm-yjzy); [USDA AMS AgTransport: Grain Inspections](https://agtransport.usda.gov/d/sruw-w49i); [USDA AMS AgTransport: Refrigerated Truck Rates and Availability](https://agtransport.usda.gov/d/acar-e3r8); [USDA AMS AgTransport: Containerized Grain data](https://agtransport.usda.gov/d/c353-2zjn); and 39 more, named in the table |
| `groundwater_levels` | [USGS Water Data API, field measurements](https://waterdata.usgs.gov/monitoring-location/AR008-335201092363201/) |
| `hospitals` | [CMS Provider of Services (QIES) Q3 2026 + Hospital Cost Report 2024](https://data.cms.gov/sites/default/files/2026-10/e5a8afbb-a1f4-4d3b-bdb9-3968e194da0e/Hospital_and_other.DATA.Q3_2026.csv) |
| `house_price_index_county` | [FHFA annual county House Price Index (developmental)](https://www.fhfa.gov/hpi/download/annual/hpi_at_county.xlsx) |
| `hpai_livestock` | [USDA APHIS HPAI detections in livestock dashboard](https://publicdashboards.dl.usda.gov/t/MRP_PUB/views/VS_Cattle_HPAIConfirmedDetections2024/HPAI2022ConfirmedDetections) |
| `hpai_mammals` | [USGS WHISPers](https://whispers.usgs.gov/event/202266) |
| `hpai_poultry` | [USDA APHIS HPAI confirmed detections dashboard](https://publicdashboards.dl.usda.gov/t/MRP_PUB/views/VS_Avian_HPAIConfirmedDetections2022/HPAI2022ConfirmedDetections) |
| `hpai_wild_birds` | [USDA APHIS wild bird avian influenza surveillance (ArcGIS)](https://services7.arcgis.com/2C1NQ7u6M6SXoa8p/arcgis/rest/services/VS_Avian_Influenza_Wild_Bird_Surveillance_Dashboard_data_view_feature_layer_/FeatureServer/0); [USGS WHISPers](https://whispers.usgs.gov/event/201739) |
| `invasive_pest_county` | [USDA NRCS PLANTS Database](https://plants.usda.gov/); [USDA APHIS PPQ](https://services7.arcgis.com/2C1NQ7u6M6SXoa8p/arcgis/rest/services/Longhorn_Tick_Reported/FeatureServer/0) |
| `irrigated_acres_county` | [LANID-US, Landsat-based Irrigation Dataset (Xie and Lark), CC BY 4.0](https://doi.org/10.5281/zenodo.24945427) |
| `irrigated_crop_insurance_county` | [USDA RMA Summary of Business by Type/Practice/Unit Structure](https://pubfs-rma.fpac.usda.gov/pub/Web_Data_Files/Summary_of_Business/state_county_crop/sobtpu_1999.zip) |
| `lmr_cattle_hogs_boxed_beef` | [USDA AMS Livestock Mandatory Reporting](https://mpr.datamart.ams.usda.gov/services/v1.1/reports/2461) |
| `lock_performance` | [USACE Lock Performance Monitoring System](https://ndc.ops.usace.army.mil/ords/lpms/stall_stoppage_json); [BTS NTAD Locks (USACE data)](https://geodata.bts.gov/datasets/usdot::locks) |
| `military_installations` | [DoD MIRTA (USACE ArcGIS)](https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/mirta/FeatureServer/1) |
| `nass_cash_rents_county` | [USDA NASS Quick Stats bulk file](https://www.nass.usda.gov/sites/default/files/datasets/qs.economics_20261222.txt.gz) |
| `nass_crops_county` | [USDA NASS Quick Stats bulk file](https://www.nass.usda.gov/sites/default/files/datasets/qs.crops_20261222.txt.gz) |
| `nass_livestock_county` | [USDA NASS Quick Stats bulk file](https://www.nass.usda.gov/sites/default/files/datasets/qs.animals_products_20261222.txt.gz) |
| `nass_state` | [USDA NASS Quick Stats bulk file](https://www.nass.usda.gov/sites/default/files/datasets/qs.animals_products_20261222.txt.gz) |
| `nass_state_stocks` | [USDA NASS Quick Stats bulk file](https://www.nass.usda.gov/sites/default/files/datasets/qs.crops_20261222.txt.gz) |
| `nursing_homes` | [CMS Provider of Services (iQIES) Q3 2026 + SNF Cost Report 2024](https://data.cms.gov/sites/default/files/2026-10/d7e32873-6bf0-4719-9048-376972900d5c/POS_iQIES.DATA.Q3_2026.csv) |
| `nutrient_monitoring` | [Water Quality Portal (USGS/EPA)](https://www.waterqualitydata.us) |
| `nutrient_stations` | [Water Quality Portal (USGS/EPA)](https://www.waterqualitydata.us) |
| `organic_crop_insurance_county` | [USDA RMA Summary of Business by Type/Practice/Unit Structure](https://pubfs-rma.fpac.usda.gov/pub/Web_Data_Files/Summary_of_Business/state_county_crop/sobtpu_1999.zip) |
| `pesticide_use_county` | [US Geological Survey, Pesticide National Synthesis Project](https://water.usgs.gov/nawqa/pnsp/usage/maps/county-level/PesticideUseEstimates/EPest.county.estimates.1992.txt) |
| `population_county` | [Census Bureau, Population Estimates Program](https://www2.census.gov/programs-surveys/popest/datasets/2000-2010/intercensal/county/co-est00int-tot.csv) |
| `poverty_county` | [US Census Bureau SAIPE](https://www2.census.gov/programs-surveys/saipe/datasets/) |
| `prisons` | [FEMA RAPT Prison Boundaries (HIFLD-derived)](https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/Prison_Boundaries_RAPT/FeatureServer/1) |
| `psd_supply_demand` | [USDA FAS PSD Online](https://apps.fas.usda.gov/psdonline/downloads/psd_alldata_csv.zip) |
| `pvp_certificates` | [USDA AMS Plant Variety Protection Office application status report](https://www.ams.usda.gov/sites/default/files/media/USPVPApplicationStatusReport.xlsx) |
| `qcew_county` | [BLS Quarterly Census of Employment and Wages](https://www.bls.gov/cew/downloadable-data-files.htm) |
| `rail_waybill_flows` | [Surface Transportation Board, Public Use Carload Waybill Sample](https://www.stb.gov/reports-data/waybill/) |
| `report_calendar` | [USDA NASS release calendar](https://www.nass.usda.gov/data-and-statistics/calendar/release-calendar.ics); [USDA OCE WASDE page](https://www.usda.gov/about-usda/general-information/staff-offices/office-chief-economist/commodity-markets/wasde-report) |
| `river_gauges` | [USGS National Water Information System](https://waterservices.usgs.gov/nwis/dv/); [USACE RiverGages](https://rivergages.mvr.usace.army.mil/WaterControl/datamining2.cfm) |
| `river_stages` | [USGS National Water Information System](https://waterservices.usgs.gov/nwis/dv/); [USACE RiverGages](https://rivergages.mvr.usace.army.mil/WaterControl/datamining2.cfm) |
| `rma_cause_of_loss` | [USDA RMA Cause of Loss (summary of business with month)](https://pubfs-rma.fpac.usda.gov/pub/Web_Data_Files/Summary_of_Business/cause_of_loss/colsom_1989.zip) |
| `rma_summary_of_business` | [USDA RMA Summary of Business (state/county/crop with coverage level)](https://pubfs-rma.fpac.usda.gov/pub/Web_Data_Files/Summary_of_Business/state_county_crop/sobcov_1989.zip) |
| `road_condition_county` | [Federal Highway Administration, Highway Performance Monitoring System 2024](https://data.transportation.gov/d/42um-tgh5) |
| `sba_loans_food_farm` | [SBA 7(a) and 504 FOIA loan data](https://data.sba.gov/sites/default/files/uploaded_resources/FOIA_504_FY1991_FY2009_asof_260930.csv) |
| `school_districts` | [NCES Common Core of Data / EDGE LEA 2024-25](https://nces.ed.gov/programs/edge/data/EDGE_GEOCODE_PUBLICLEA_2425.zip) |
| `school_meals_state` | [USDA FNS Child Nutrition tables](https://www.fna.usda.gov/sites/default/files/resource-files/01slfypart-12.xlsx) |
| `schools` | [NCES Common Core of Data / EDGE 2024-25](https://services1.arcgis.com/Ua5sjt3LWTPigjyD/arcgis/rest/services/School_Characteristics_Current/FeatureServer/1) |
| `snap_participation` | [USDA FNS SNAP bi-annual (January and July) project-area data, FNS-388A](https://www.fna.usda.gov/sites/default/files/resource-files/snap-zip-fns388a-2.zip); [USDA FNS SNAP monthly state participation](https://www.fna.usda.gov/sites/default/files/resource-files/snap-zip-fy69tocurrent-12.zip) |
| `snap_retailers` | [USDA FNS SNAP Retailer Location data](https://usda-snap-retailers-usda-fns.hub.arcgis.com/datasets/snap-retailer-locator/explore) |
| `snap_retailers_history` | [USDA FNS Historical SNAP Retailer Locator Data 2005-2025](https://www.fns.usda.gov/sites/default/files/resource-files/snap-retailer-locator-data2005-2025.zip) |
| `soil_productivity_county` | [USDA NRCS Soil Data Access (SSURGO), NCCPI v3](https://sdmdataaccess.nrcs.usda.gov/Tabular/post.rest) |
| `soils_county` | [USDA NRCS Soil Data Access (SSURGO)](https://sdmdataaccess.sc.egov.usda.gov/Tabular/post.rest) |
| `state_ag_exports` | [USDA Economic Research Service, State Agricultural Trade Data](https://www.ers.usda.gov/media/5420/csv-comma-separated-values-format-of-all-data.csv) |
| `storm_events` | [NOAA NCEI Storm Events Database (details)](https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1950_c20260323.csv.gz) |
| `storm_events_zone_counties` | [NOAA Storm Events matched with NWS zone-county correlation file](https://www.weather.gov/source/gis/Shapefiles/County/bp16ap26.dbx) |
| `usda_disaster_designations` | [USDA Farm Service Agency disaster designation county files](https://www.fsa.usda.gov/sites/default/files/2024-12/METADATA_CY2021_PRES_20241211.xlsx) |
| `usfs_allotments` | [USFS Enterprise Data Warehouse - Range Allotment](https://apps.fs.usda.gov/arcx/rest/services/EDW/EDW_RangeManagement_01/MapServer/0) |
| `usgs_streamflow_monthly` | [USGS National Water Information System statistics service](https://waterservices.usgs.gov/nwis/stat/) |
| `usgs_wells` | [USGS National Water Information System, site service](https://waterdata.usgs.gov/monitoring-location/AR008-331103091063001/) |
| `vet_shortage_areas` | [USDA NIFA VMLRP shortage situations](https://www.nifa.usda.gov/vmlrp-map) |
| `wasde` | [USDA OCE WASDE report data](https://www.usda.gov/sites/default/files/documents/oce-wasde-report-data-2010-04-to-2015-12.zip) |
| `water_docks` | [US Army Corps of Engineers, Navigation and Civil Works open data](https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/Docks/FeatureServer/0) |
| `water_ports` | [US Army Corps of Engineers, Navigation and Civil Works open data](https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/Principal_Ports/FeatureServer/0) |
| `waterborne_commerce` | [USACE Waterborne Commerce Statistics Center (NDC digital library)](https://ndclibrary.sec.usace.army.mil/api/download) |
| `waterway_link_tonnage` | [US Army Corps of Engineers, Navigation and Civil Works open data](https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/Link_Tonnages/FeatureServer/0) |
| `waterways` | Built from the other tables here |
| `weather_county_daily_season` | [NOAA NCEI nClimGrid-Daily v1.0.0 county averages (NOAA Open Data bucket)](https://noaa-nclimgrid-daily-pds.s3.amazonaws.com/access/averages/) |
| `weather_county_growing_months` | [NOAA NCEI nClimGrid-Daily v1.0.0 county averages (NOAA Open Data bucket)](https://noaa-nclimgrid-daily-pds.s3.amazonaws.com/access/averages/) |
| `weather_county_wheat_season` | [NOAA NCEI nClimGrid-Daily v1.0.0 county averages (NOAA Open Data bucket)](https://noaa-nclimgrid-daily-pds.s3.amazonaws.com/access/averages/) |
| `wic_participation` | [USDA FNS WIC program data](https://www.fna.usda.gov/sites/default/files/resource-files/26wifypart-12.xlsx) |
| `wildlife_health_events` | [USGS WHISPers](https://whispers.usgs.gov/event/10000) |

## County panel

| Table behind the measure | Source | Pulled |
| --- | --- | --- |
| `afida_foreign_land` | [USDA FSA AFIDA detailed holdings data (summed by county/state and country); USDA FSA AFIDA detailed holdings data](https://www.fsa.usda.gov/sites/default/files/2024-12/AFIDA%20YR2022%20Holdings%20Data.xlsx) | 2026-12-23 |
| `ag_truckers` | [FMCSA Company Census File](https://data.transportation.gov/d/az4n-8mr2) | 2026-12-29 |
| `bridges` | [Federal Highway Administration, National Bridge Inventory (via BTS National Transportation Atlas)](https://geodata.bts.gov/datasets/national-bridge-inventory) | 2026-12-28 |
| `building_permits_county` | [US Census Bureau Building Permits Survey](https://www2.census.gov/econ/bps/County/) | 2026-12-25 |
| `business_dynamics_county` | [US Census Bureau Business Dynamics Statistics](https://www.census.gov/data/datasets/time-series/econ/bds/bds-datasets.html) | 2026-12-25 |
| `census_ag_county` | [USDA NASS Quick Stats bulk file](https://www.nass.usda.gov/sites/default/files/datasets/qs.census2017.txt.gz) | 2026-12-22 |
| `climate_county_monthly` | [NOAA NCEI nClimDiv county data](https://www.ncei.noaa.gov/pub/data/cirs/climdiv/) | 2026-12-22 |
| `cropland_county` | [USDA NASS Cropland Data Layer county pixel counts](https://www.nass.usda.gov/sites/default/files/Research_and_Science/Cropland/docs/County_Pixel_Count.zip) | 2026-12-22 |
| `crp_enrollment_county` | [USDA FSA CRP History by County 1986-2025; USDA FSA CRP Practices by County, September 2025; USDA FSA CRP Monthly Summary, October 2026](https://www.fsa.usda.gov/sites/default/files/2025-12/CRPPracticesbyCountySEP25.xlsx) | 2026-12-22 |
| `disaster_declarations` | [OpenFEMA Disaster Declarations Summaries v2](https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries) | 2026-12-22 |
| `drought_county_weekly` | [U.S. Drought Monitor (NDMC/USDA/NOAA) data services](https://usdmdataservices.unl.edu/api/CountyStatistics/) | 2026-12-22 |
| `ers_county_codes` | [USDA Economic Research Service](https://www.ers.usda.gov/data-products/county-typology-codes) | 2026-12-25 |
| `federal_food_contracts` | [USAspending.gov custom award download (contract transactions), PSC group 89](https://api.usaspending.gov/api/v2/download/transactions/) | 2026-12-23 |
| `food_environment_atlas` | [USDA ERS Food Environment Atlas](https://www.ers.usda.gov/media/5570/food-environment-atlas-csv-files.zip) | 2026-12-23 |
| `freight_terminals` | [US Army Engineer Research and Development Center, US Freight Transload Facilities (hosted by US DOT); Bureau of Transportation Statistics, National Transportation Atlas Database](https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/ERDC_US_Freight_Transload_Facilities/FeatureServer) | 2026-12-28 |
| `fsa_arc_county_yields` | [USDA FSA ARC-CO county yields, revenues and payment rates](https://www.fsa.usda.gov/resources/programs/arc-plc/program-data) | 2026-12-25 |
| `fsa_base_acres_county` | [USDA FSA ARC/PLC base acres and PLC yields](https://www.fsa.usda.gov/resources/programs/arc-plc/program-data) | 2026-12-25 |
| `fsa_crop_acreage_county` | [USDA FSA Crop Acreage Data (FOIA electronic reading room)](https://www.fsa.usda.gov/tools/informational/freedom-information-act-foia/electronic-reading-room/frequently-requested/crop-acreage-data) | 2026-12-25 |
| `fsa_payments_county` | [USDA FSA payment files (FOIA electronic reading room)](https://www.fsa.usda.gov/tools/informational/freedom-information-act-foia/electronic-reading-room/frequently-requested/payment-files) | 2026-12-23 |
| `fsis_establishments` | [USDA FSIS MPI Directory by Establishment Name](https://www.fsis.usda.gov/sites/default/files/media_file/documents/MPI_Directory_by_Establishment_Name.csv) | 2026-12-22 |
| `h2a_worksites` | [DOL SeasonalJobs.dol.gov 9142A data feed](https://seasonaljobs.dol.gov/feeds) | 2026-12-23 |
| `house_price_index_county` | [FHFA annual county House Price Index (developmental)](https://www.fhfa.gov/hpi/download/annual/hpi_at_county.xlsx) | 2026-12-25 |
| `irrigated_acres_county` | [LANID-US, Landsat-based Irrigation Dataset (Xie and Lark), CC BY 4.0](https://doi.org/10.5281/zenodo.5548555) | 2026-12-23 |
| `irrigated_crop_insurance_county` | [USDA RMA Summary of Business by Type/Practice/Unit Structure](https://pubfs-rma.fpac.usda.gov/pub/Web_Data_Files/Summary_of_Business/state_county_crop/sobtpu_1999.zip) | 2026-12-25 |
| `nass_cash_rents_county` | [USDA NASS Quick Stats bulk file](https://www.nass.usda.gov/sites/default/files/datasets/qs.economics_20261222.txt.gz) | 2026-12-22 |
| `nass_crops_county` | [USDA NASS Quick Stats bulk file](https://www.nass.usda.gov/sites/default/files/datasets/qs.crops_20261222.txt.gz) | 2026-12-22 |
| `nass_livestock_county` | [USDA NASS Quick Stats bulk file](https://www.nass.usda.gov/sites/default/files/datasets/qs.animals_products_20261222.txt.gz) | 2026-12-22 |
| `organic_crop_insurance_county` | [USDA RMA Summary of Business by Type/Practice/Unit Structure](https://pubfs-rma.fpac.usda.gov/pub/Web_Data_Files/Summary_of_Business/state_county_crop/sobtpu_1999.zip) | 2026-12-25 |
| `organic_operations` | [USDA AMS Organic INTEGRITY Database monthly snapshot](https://organic.ams.usda.gov/integrity/Reports/DataHistory) | 2026-12-23 |
| `pesticide_use_county` | [US Geological Survey, Pesticide National Synthesis Project](https://water.usgs.gov/nawqa/pnsp/usage/maps/county-level/PesticideUseEstimates/EPest.county.estimates.1992.txt) | 2026-12-25 |
| `population_county` | [Census Bureau, Population Estimates Program](https://www.census.gov/programs-surveys/popest.html) | 2026-12-23 |
| `poverty_county` | [US Census Bureau SAIPE](https://www2.census.gov/programs-surveys/saipe/datasets/) | 2026-12-22 |
| `qcew_county` | [BLS Quarterly Census of Employment and Wages](https://www.bls.gov/cew/downloadable-data-files.htm) | 2026-12-22 |
| `rma_cause_of_loss` | [USDA RMA Cause of Loss (summary of business with month)](https://pubfs-rma.fpac.usda.gov/pub/Web_Data_Files/Summary_of_Business/cause_of_loss/colsom_1989.zip) | 2026-12-22 |
| `rma_summary_of_business` | [USDA RMA Summary of Business (state/county/crop with coverage level)](https://pubfs-rma.fpac.usda.gov/pub/Web_Data_Files/Summary_of_Business/state_county_crop/sobcov_1989.zip) | 2026-12-22 |
| `road_condition_county` | [Federal Highway Administration, Highway Performance Monitoring System 2024](https://data.transportation.gov/d/42um-tgh5) | 2026-12-28 |
| `sba_loans_food_farm` | [SBA 7(a) and 504 FOIA loan data](https://data.sba.gov/sites/default/files/uploaded_resources/FOIA_504_FY1991_FY2009_asof_260930.csv) | 2026-12-25 |
| `snap_participation` | [USDA FNS SNAP monthly state participation; USDA FNS SNAP bi-annual (January and July) project-area data, FNS-388A](https://www.fna.usda.gov/sites/default/files/resource-files/snap-zip-fns388a-2.zip) | 2026-12-23 |
| `snap_retailers_history` | [USDA FNS Historical SNAP Retailer Locator Data 2005-2025](https://www.fns.usda.gov/sites/default/files/resource-files/snap-retailer-locator-data2005-2025.zip) | 2026-12-22 |
| `soil_productivity_county` | [USDA NRCS Soil Data Access (SSURGO), NCCPI v3](https://sdmdataaccess.nrcs.usda.gov/Tabular/post.rest) | 2026-12-25 |
| `soils_county` | [USDA NRCS Soil Data Access (SSURGO)](https://sdmdataaccess.sc.egov.usda.gov/Tabular/post.rest) | 2026-12-22 |
| `storm_events` | [NOAA NCEI Storm Events Database (details)](https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1950_c20260323.csv.gz) | 2026-12-25 |
| `ttb_permits` | [TTB FOIA List of Permittees](https://www.ttb.gov/public-information/foia/list-of-permittees) | 2026-12-23 |
| `water_docks` | [US Army Corps of Engineers, Navigation and Civil Works open data](https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/Docks/FeatureServer/0) | 2026-12-28 |
| `weather_county_daily_season` | [NOAA NCEI nClimGrid-Daily v1.0.0 county averages (NOAA Open Data bucket)](https://noaa-nclimgrid-daily-pds.s3.amazonaws.com/access/averages/) | 2026-12-25 |
| `weather_county_wheat_season` | [NOAA NCEI nClimGrid-Daily v1.0.0 county averages (NOAA Open Data bucket)](https://noaa-nclimgrid-daily-pds.s3.amazonaws.com/access/averages/) | 2026-12-26 |
