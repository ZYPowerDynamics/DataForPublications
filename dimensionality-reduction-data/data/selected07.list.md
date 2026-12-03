# selected07

Drawn from `one_year_full_direct_wind_CCGT_processed.npy` for 1 September 2025 through 31 August 2026.

The source matrix has 17,520 half-hours and 226 directly connected units. A cell is the per-unit capacity factor `max(average power in MW, 0) / registered generation capacity`. Negatives are already clamped to 0. Columns whose clamped power is always below 0.1 MW are already absent, as is T_GRMO-1 because its registered generation capacity is 0.

Directly connected means `bmUnitType` `T`. Wind means `fuelType` `WIND`. Combined-cycle gas turbine means `fuelType` `CCGT`.

| Pool | Units in the source | Drawn |
|---|---:|---:|
| Directly connected wind | 176 | 14 |
| Directly connected CCGT | 50 | 15 |

The draw is without replacement inside this matrix. Each index comes from the Intel RDSEED instruction on this machine. RDSEED reads the CPU hardware entropy source. Values that would bias a remainder are discarded. There is no seed, so this draw cannot be repeated from a number. The saved column order is bmUnit ascending inside the wind block, then bmUnit ascending inside the CCGT block. Sorting does not change which units were drawn.

`column_index` is the column in `selected07.npy`. `processed_column_index` is the column in `one_year_full_direct_wind_CCGT_processed.npy`. `source_column_index` is the column in `one_year_full.npy`. `generationCapacity` is the registered generation capacity in MW.

## Directly connected wind

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 0 | 55 | 9259 | T_DDGNO-3 | Dudgeon Generator BMU 3 | Dudgeon Offshore Wind Ltd | 102 | 17520 |
| 1 | 68 | 9295 | T_EDINW-1 | Edinbane Windfarm | Vattenfall Wind Power Ltd | 41.4 | 17520 |
| 2 | 78 | 9332 | T_GANW-22 | Galloper OSP 22 | Galloper Offshore WindFarm Ltd | 385.82 | 17520 |
| 3 | 123 | 9451 | T_LARYW-1 | London Array BMU1 | London Array Limited | 171 | 17520 |
| 4 | 126 | 9454 | T_LARYW-4 | London Array BMU4 | London Array Limited | 191.099 | 17520 |
| 5 | 134 | 9479 | T_MILWW-1 | MILWW | Millennium Wind Energy Ltd | 65 | 17520 |
| 6 | 137 | 9489 | T_MOWEO-2 | Moray East OWF2 | Moray Offshore Wind East Ltd | 300 | 17520 |
| 7 | 142 | 9494 | T_MOWWO-4 | Moray West OWF4 | Moray Offshore Wind West Ltd | 287 | 17520 |
| 8 | 160 | 9549 | T_RCBKO-2 | RACE_BANK_Z02 | Race Bank Wind Farm Ltd | 290 | 17520 |
| 9 | 174 | 9578 | T_SGRWO-1 | Seagreen1 Offshore WF 1 | Seagreen Wind Energy Limited | 358 | 17520 |
| 10 | 176 | 9580 | T_SGRWO-3 | Seagreen1 Offshore WF 3 | Seagreen Wind Energy Limited | 374.618 | 17520 |
| 11 | 209 | 9666 | T_VKNGW-3 | Viking Energy Windfarm BMU-3 | Viking Energy Wind Farm LLP | 121.8 | 17520 |
| 12 | 210 | 9667 | T_VKNGW-4 | Viking Energy Windfarm BMU-4 | Viking Energy Wind Farm LLP | 121.8 | 17520 |
| 13 | 216 | 9675 | T_WDRGW-1 | Windy Rig Wind Farm | Windy Rig Wind Farm Limited | 42.8 | 17520 |

## Directly connected combined-cycle gas turbine

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 14 | 21 | 9189 | T_CARR-1 | Carrington Power Ltd - Unit 1 | Carrington Power Ltd | 470 | 17520 |
| 15 | 23 | 9192 | T_CDCL-1 | T_CDCL-1 | Uniper UK Limited | 445 | 17520 |
| 16 | 31 | 9203 | T_CNQPS-4 | T_CNQPS-4 | Uniper UK Limited | 356 | 17520 |
| 17 | 69 | 9296 | T_EECL-1 | Enfield Energy Centre Ltd BMU1 | Uniper UK Limited | 444 | 17520 |
| 18 | 89 | 9352 | T_GRAI-8 | T_GRAI-8 | Uniper UK Limited | 468 | 17520 |
| 19 | 111 | 9405 | T_HUMR-1 | HUMR-1 | VPI Immingham LLP | 1283 | 17520 |
| 20 | 116 | 9425 | T_KILLPG-1 | T_KILLPG-1 | Uniper UK Limited | 311 | 17520 |
| 21 | 150 | 9517 | T_PEHE-1 | Peterhead Block 1 | SSE Thermal Generation | 1200 | 17520 |
| 22 | 152 | 9521 | T_PEMB-21 | Pembroke Unit 21 | RWE Generation UK plc | 475 | 17520 |
| 23 | 153 | 9522 | T_PEMB-31 | Pembroke Unit 31 | RWE Generation UK plc | 475 | 17520 |
| 24 | 154 | 9523 | T_PEMB-41 | Pembroke Unit 41 | RWE Generation UK plc | 475 | 17520 |
| 25 | 170 | 9566 | T_SCCL-2 | Unit 2 | SCCL | 409.1 | 17520 |
| 26 | 173 | 9570 | T_SEAB-2 | Seabank Power Module 2 | Seabank Power Limited | 406 | 17520 |
| 27 | 189 | 9606 | T_STAY-1 | Staythorpe Unit 1 | RWE Generation UK plc | 464 | 17520 |
| 28 | 197 | 9618 | T_SUTB-1 | BMUid for Sutton Bridge Power | SUTTON BRIDGE POWER GENERATION | 850 | 17520 |
