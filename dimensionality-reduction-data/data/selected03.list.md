# selected03

Drawn from `one_year_full_direct_wind_CCGT_processed.npy` for 1 September 2025 through 31 August 2026.

The source matrix has 17,520 half-hours and 226 directly connected units. A cell is the per-unit capacity factor `max(average power in MW, 0) / registered generation capacity`. Negatives are already clamped to 0. Columns whose clamped power is always below 0.1 MW are already absent, as is T_GRMO-1 because its registered generation capacity is 0.

Directly connected means `bmUnitType` `T`. Wind means `fuelType` `WIND`. Combined-cycle gas turbine means `fuelType` `CCGT`.

| Pool | Units in the source | Drawn |
|---|---:|---:|
| Directly connected wind | 176 | 14 |
| Directly connected CCGT | 50 | 15 |

The draw is without replacement inside this matrix. Each index comes from the Intel RDSEED instruction on this machine. RDSEED reads the CPU hardware entropy source. Values that would bias a remainder are discarded. There is no seed, so this draw cannot be repeated from a number. The saved column order is bmUnit ascending inside the wind block, then bmUnit ascending inside the CCGT block. Sorting does not change which units were drawn.

`column_index` is the column in `selected03.npy`. `processed_column_index` is the column in `one_year_full_direct_wind_CCGT_processed.npy`. `source_column_index` is the column in `one_year_full.npy`. `generationCapacity` is the registered generation capacity in MW.

## Directly connected wind

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 0 | 19 | 9178 | T_BRBEO-1 | BURBO_EXTENSION | Burbo Extension Limited | 257.7 | 17520 |
| 1 | 27 | 9197 | T_CLDSW-1 | Clyde South | Clyde Windfarm (Scotland) Ltd | 150 | 17520 |
| 2 | 47 | 9246 | T_DBAWO-2 | Dogger Bank A Offshore WF 2 | Doggerbank OWF Project 1 | 304 | 17520 |
| 3 | 64 | 9289 | T_DUNGW-1 | Dunmglass Windfarm 1 | Dunmaglass Wind Farm Limited | 100 | 17520 |
| 4 | 76 | 9330 | T_GANW-11 | Galloper OSP 11 | Galloper Offshore WindFarm Ltd | 88 | 17520 |
| 5 | 83 | 9341 | T_GNFSW-1 | Gunfleet Sands 1 | Gunfleet Sands Limited | 108 | 17520 |
| 6 | 90 | 9358 | T_GRGBW-1 | Greater Gabbard Module 1 | Greater Gabbard Offshore Winds | 205 | 17520 |
| 7 | 94 | 9362 | T_GRIFW-2 | Griffin Wind Farm 2 | Griffin Wind Farm Ltd | 104 | 17520 |
| 8 | 106 | 9396 | T_HOWAO-3 | HORNSEA_1C | Hornsea 1 Limited | 400 | 17520 |
| 9 | 133 | 9476 | T_MIDMW-1 | MIDDLE MUIR WIND FARM | OnPath Energy Limited | 51 | 17520 |
| 10 | 141 | 9493 | T_MOWWO-3 | Moray West OWF3 | Moray Offshore Wind West Ltd | 143 | 17520 |
| 11 | 167 | 9562 | T_SAKNW-1 | Sandy Knowe Wind Farm | Sandy Knowe Wind Farm Ltd | 87 | 17520 |
| 12 | 185 | 9598 | T_SOFOW-12 | Sofia Offshore Wind BMU 2 | Sofia Offshore Wind Farm Ltd | 457 | 13054 |
| 13 | 195 | 9615 | T_STLGW-3 | Stronelairg Windfarm 3 | Stronelairg Windfarm Limited | 108 | 17520 |

## Directly connected combined-cycle gas turbine

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 14 | 21 | 9189 | T_CARR-1 | Carrington Power Ltd - Unit 1 | Carrington Power Ltd | 470 | 17520 |
| 15 | 28 | 9200 | T_CNQPS-1 | T_CNQPS-1 | Uniper UK Limited | 351.162 | 17520 |
| 16 | 31 | 9203 | T_CNQPS-4 | T_CNQPS-4 | Uniper UK Limited | 356 | 17520 |
| 17 | 89 | 9352 | T_GRAI-8 | T_GRAI-8 | Uniper UK Limited | 468 | 17520 |
| 18 | 116 | 9425 | T_KILLPG-1 | T_KILLPG-1 | Uniper UK Limited | 311 | 17520 |
| 19 | 117 | 9426 | T_KILLPG-2 | T_KILLPG-2 | Uniper UK Limited | 316 | 17520 |
| 20 | 143 | 9495 | T_MRWD-1 | Marchwood Power Ltd | Marchwood Power Limited | 920 | 17520 |
| 21 | 153 | 9522 | T_PEMB-31 | Pembroke Unit 31 | RWE Generation UK plc | 475 | 17520 |
| 22 | 155 | 9524 | T_PEMB-51 | Pembroke Unit 51 | RWE Generation UK plc | 475 | 17520 |
| 23 | 173 | 9570 | T_SEAB-2 | Seabank Power Module 2 | Seabank Power Limited | 406 | 17520 |
| 24 | 181 | 9585 | T_SHBA-2 | SOUTH HUMBER BANK P/S PHASE 2 | EP UK INVESTMENTS LIMITED | 580 | 17520 |
| 25 | 188 | 9605 | T_SPLN-1 | Spalding Power Station | Spalding Energy Company Ltd | 950 | 17520 |
| 26 | 190 | 9607 | T_STAY-2 | Staythorpe Unit 2 | RWE Generation UK plc | 464 | 17520 |
| 27 | 191 | 9608 | T_STAY-3 | Staythorpe Unit 3 | RWE Generation UK plc | 464 | 17520 |
| 28 | 213 | 9670 | T_WBURB-3 | West Burton B Unit 3 | West Burton B Limited | 470 | 17520 |
