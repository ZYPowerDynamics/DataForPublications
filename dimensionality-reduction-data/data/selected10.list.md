# selected10

Drawn from `one_year_full_direct_wind_CCGT_processed.npy` for 1 September 2025 through 31 August 2026.

The source matrix has 17,520 half-hours and 226 directly connected units. A cell is the per-unit capacity factor `max(average power in MW, 0) / registered generation capacity`. Negatives are already clamped to 0. Columns whose clamped power is always below 0.1 MW are already absent, as is T_GRMO-1 because its registered generation capacity is 0.

Directly connected means `bmUnitType` `T`. Wind means `fuelType` `WIND`. Combined-cycle gas turbine means `fuelType` `CCGT`.

| Pool | Units in the source | Drawn |
|---|---:|---:|
| Directly connected wind | 176 | 14 |
| Directly connected CCGT | 50 | 15 |

The draw is without replacement inside this matrix. Each index comes from the Intel RDSEED instruction on this machine. RDSEED reads the CPU hardware entropy source. Values that would bias a remainder are discarded. There is no seed, so this draw cannot be repeated from a number. The saved column order is bmUnit ascending inside the wind block, then bmUnit ascending inside the CCGT block. Sorting does not change which units were drawn.

`column_index` is the column in `selected10.npy`. `processed_column_index` is the column in `one_year_full_direct_wind_CCGT_processed.npy`. `source_column_index` is the column in `one_year_full.npy`. `generationCapacity` is the registered generation capacity in MW.

## Directly connected wind

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 0 | 1 | 9144 | T_ACHRW-1 | AChruach Wind Farm | Mobius Renewables Gen. (GB2 | 42.6 | 17520 |
| 1 | 6 | 9149 | T_ARCHW-1 | Arecleoch | SP Renewables (UK) Limited | 114 | 17520 |
| 2 | 26 | 9196 | T_CLDNW-1 | Clyde North | Clyde Windfarm (Scotland) Ltd | 200 | 17520 |
| 3 | 43 | 9238 | T_CUMHW-2 | T_CUMHW-2 | CUMBERHEAD WEST WIND FARM LTD | 126 | 13294 |
| 4 | 53 | 9257 | T_DDGNO-1 | Dudgeon Generator BMU 1 | Dudgeon Offshore Wind Ltd | 108 | 17520 |
| 5 | 62 | 9277 | T_DOUGW-1 | T-DOUGW-1 | Erova Energy Limited | 45 | 17520 |
| 6 | 93 | 9361 | T_GRIFW-1 | Griffin Wind Farm 1 | Griffin Wind Farm Ltd | 102 | 17520 |
| 7 | 97 | 9368 | T_GYMR-26 | GyM OSPW 26 | Gwynt y Mor Offshore Wind Farm | 148 | 17520 |
| 8 | 105 | 9395 | T_HOWAO-2 | HORNSEA_1B | Hornsea 1 Limited | 400 | 17520 |
| 9 | 119 | 9441 | T_KPMRW-1 | KYPE MUIR WIND FARM | OnPath Energy Limited | 89 | 17520 |
| 10 | 121 | 9447 | T_KYPEW-1 | KYPE MUIR EXT WIND FARM | Kype Extension Wind Farm Ltd | 67 | 17520 |
| 11 | 125 | 9453 | T_LARYW-3 | London Array BMU3 | London Array Limited | 171 | 17520 |
| 12 | 148 | 9506 | T_NOKYW-2 | North Kyle Wind Farm-2 | North Kyle Wind farm Ltd | 106 | 17520 |
| 13 | 177 | 9581 | T_SGRWO-4 | Seagreen1 Offshore WF 4 | Seagreen Wind Energy Limited | 140 | 17520 |

## Directly connected combined-cycle gas turbine

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 14 | 29 | 9201 | T_CNQPS-2 | T_CNQPS-2 | Uniper UK Limited | 352 | 17520 |
| 15 | 32 | 9211 | T_COSO-1 | Coryton Power Station | Coryton Energy Company Ltd | 856.186 | 17520 |
| 16 | 57 | 9263 | T_DIDCB5 | Didcot B main unit 5 | RWE Generation UK plc | 770 | 17520 |
| 17 | 112 | 9418 | T_KEAD-1 | KGL CCGT 1 | Keadby Generation Limited | 764 | 17520 |
| 18 | 117 | 9426 | T_KILLPG-2 | T_KILLPG-2 | Uniper UK Limited | 316 | 17520 |
| 19 | 127 | 9455 | T_LBAR-1 | Little Barford main unit 1 | RWE Generation UK plc | 750 | 17520 |
| 20 | 132 | 9475 | T_MEDP-1 | Medway Power | Medway Power Ltd | 750 | 17520 |
| 21 | 151 | 9520 | T_PEMB-11 | Pembroke Unit 11 | RWE Generation UK plc | 475 | 17520 |
| 22 | 153 | 9522 | T_PEMB-31 | Pembroke Unit 31 | RWE Generation UK plc | 475 | 17520 |
| 23 | 170 | 9566 | T_SCCL-2 | Unit 2 | SCCL | 409.1 | 17520 |
| 24 | 171 | 9567 | T_SCCL-3 | Unit 3 | SCCL | 409.3 | 17520 |
| 25 | 180 | 9584 | T_SHBA-1 | SOUTH HUMBER BANK P/S PHASE 1 | EP UK INVESTMENTS LIMITED | 821.4 | 17520 |
| 26 | 181 | 9585 | T_SHBA-2 | SOUTH HUMBER BANK P/S PHASE 2 | EP UK INVESTMENTS LIMITED | 580 | 17520 |
| 27 | 192 | 9609 | T_STAY-4 | Staythorpe Unit 4 | RWE Generation UK plc | 464 | 17520 |
| 28 | 198 | 9620 | T_SVRP-10 | Dong Energy Severn Power Ut 10 | Severn Power Limited | 425 | 17520 |
