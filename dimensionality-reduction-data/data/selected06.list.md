# selected06

Drawn from `one_year_full_direct_wind_CCGT_processed.npy` for 1 September 2025 through 31 August 2026.

The source matrix has 17,520 half-hours and 226 directly connected units. A cell is the per-unit capacity factor `max(average power in MW, 0) / registered generation capacity`. Negatives are already clamped to 0. Columns whose clamped power is always below 0.1 MW are already absent, as is T_GRMO-1 because its registered generation capacity is 0.

Directly connected means `bmUnitType` `T`. Wind means `fuelType` `WIND`. Combined-cycle gas turbine means `fuelType` `CCGT`.

| Pool | Units in the source | Drawn |
|---|---:|---:|
| Directly connected wind | 176 | 14 |
| Directly connected CCGT | 50 | 15 |

The draw is without replacement inside this matrix. Each index comes from the Intel RDSEED instruction on this machine. RDSEED reads the CPU hardware entropy source. Values that would bias a remainder are discarded. There is no seed, so this draw cannot be repeated from a number. The saved column order is bmUnit ascending inside the wind block, then bmUnit ascending inside the CCGT block. Sorting does not change which units were drawn.

`column_index` is the column in `selected06.npy`. `processed_column_index` is the column in `one_year_full_direct_wind_CCGT_processed.npy`. `source_column_index` is the column in `one_year_full.npy`. `generationCapacity` is the registered generation capacity in MW.

## Directly connected wind

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 0 | 15 | 9170 | T_BLKWW-1 | Blackcraig Windfarm | Blackcraig Wind Farm Limited | 56.216 | 17520 |
| 1 | 19 | 9178 | T_BRBEO-1 | BURBO_EXTENSION | Burbo Extension Limited | 257.7 | 17520 |
| 2 | 34 | 9221 | T_CRDEW-1 | Crossdykes WF-1 | EDF Energy Customers Limited | 24 | 17520 |
| 3 | 38 | 9227 | T_CRMLW-1 | Corriemoillie | EDF Energy Customers Limited | 48 | 17520 |
| 4 | 56 | 9260 | T_DDGNO-4 | Dudgeon Generator BMU 4 | Dudgeon Offshore Wind Ltd | 102 | 17520 |
| 5 | 65 | 9290 | T_DWEXW-1 | Douglas West Extension | Douglas West Extension Ltd | 65.51 | 16032 |
| 6 | 72 | 9308 | T_FALGW-1 | Fallago Rig Wind Farm | Fallago Rig Wind Farm Limited | 144 | 17520 |
| 7 | 76 | 9330 | T_GANW-11 | Galloper OSP 11 | Galloper Offshore WindFarm Ltd | 88 | 17520 |
| 8 | 126 | 9454 | T_LARYW-4 | London Array BMU4 | London Array Limited | 191.099 | 17520 |
| 9 | 130 | 9466 | T_LNCSW-1 | Lincs wind farm offshore BMU1 | Lincs Wind Farm Ltd | 150 | 17520 |
| 10 | 160 | 9549 | T_RCBKO-2 | RACE_BANK_Z02 | Race Bank Wind Farm Ltd | 290 | 17520 |
| 11 | 167 | 9562 | T_SAKNW-1 | Sandy Knowe Wind Farm | Sandy Knowe Wind Farm Ltd | 87 | 17520 |
| 12 | 183 | 9587 | T_SHRSW-2 | Sheringham Shoal Unit 2 | Scira Offshore Energy Limited | 158.4 | 17520 |
| 13 | 217 | 9676 | T_WHIHW-1 | Whiteside Hill WF | Whiteside Hill | 27.52 | 17520 |

## Directly connected combined-cycle gas turbine

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 14 | 23 | 9192 | T_CDCL-1 | T_CDCL-1 | Uniper UK Limited | 445 | 17520 |
| 15 | 31 | 9203 | T_CNQPS-4 | T_CNQPS-4 | Uniper UK Limited | 356 | 17520 |
| 16 | 57 | 9263 | T_DIDCB5 | Didcot B main unit 5 | RWE Generation UK plc | 770 | 17520 |
| 17 | 88 | 9351 | T_GRAI-7 | T_GRAI-7 | Uniper UK Limited | 468 | 17520 |
| 18 | 122 | 9448 | T_LAGA-1 | Langage Power Station | EP UK INVESTMENTS LIMITED | 905 | 17520 |
| 19 | 150 | 9517 | T_PEHE-1 | Peterhead Block 1 | SSE Thermal Generation | 1200 | 17520 |
| 20 | 152 | 9521 | T_PEMB-21 | Pembroke Unit 21 | RWE Generation UK plc | 475 | 17520 |
| 21 | 154 | 9523 | T_PEMB-41 | Pembroke Unit 41 | RWE Generation UK plc | 475 | 17520 |
| 22 | 169 | 9565 | T_SCCL-1 | Unit 1 | SCCL | 408.2 | 17520 |
| 23 | 171 | 9567 | T_SCCL-3 | Unit 3 | SCCL | 409.3 | 17520 |
| 24 | 180 | 9584 | T_SHBA-1 | SOUTH HUMBER BANK P/S PHASE 1 | EP UK INVESTMENTS LIMITED | 821.4 | 17520 |
| 25 | 190 | 9607 | T_STAY-2 | Staythorpe Unit 2 | RWE Generation UK plc | 464 | 17520 |
| 26 | 197 | 9618 | T_SUTB-1 | BMUid for Sutton Bridge Power | SUTTON BRIDGE POWER GENERATION | 850 | 17520 |
| 27 | 198 | 9620 | T_SVRP-10 | Dong Energy Severn Power Ut 10 | Severn Power Limited | 425 | 17520 |
| 28 | 211 | 9668 | T_WBURB-1 | West Burton B Unit 1 | West Burton B Limited | 470 | 17520 |
