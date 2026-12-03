# selected01

Drawn from `one_year_full_direct_wind_CCGT_processed.npy` for 1 September 2025 through 31 August 2026.

The source matrix has 17,520 half-hours and 226 directly connected units. A cell is the per-unit capacity factor `max(average power in MW, 0) / registered generation capacity`. Negatives are already clamped to 0. Columns whose clamped power is always below 0.1 MW are already absent, as is T_GRMO-1 because its registered generation capacity is 0.

Directly connected means `bmUnitType` `T`. Wind means `fuelType` `WIND`. Combined-cycle gas turbine means `fuelType` `CCGT`.

| Pool | Units in the source | Drawn |
|---|---:|---:|
| Directly connected wind | 176 | 14 |
| Directly connected CCGT | 50 | 15 |

The draw is without replacement inside this matrix. Each index comes from the Intel RDSEED instruction on this machine. RDSEED reads the CPU hardware entropy source. Values that would bias a remainder are discarded. There is no seed, so this draw cannot be repeated from a number. The saved column order is bmUnit ascending inside the wind block, then bmUnit ascending inside the CCGT block. Sorting does not change which units were drawn.

`column_index` is the column in `selected01.npy`. `processed_column_index` is the column in `one_year_full_direct_wind_CCGT_processed.npy`. `source_column_index` is the column in `one_year_full.npy`. `generationCapacity` is the registered generation capacity in MW.

## Directly connected wind

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 0 | 2 | 9145 | T_AFTOW-1 | Afton Wind Farm | Afton Wind Farm Limited | 50 | 17520 |
| 1 | 13 | 9161 | T_BENBW-1 | Benbrack WF | Benbrack Wind Farm Limited | 67 | 17520 |
| 2 | 27 | 9197 | T_CLDSW-1 | Clyde South | Clyde Windfarm (Scotland) Ltd | 150 | 17520 |
| 3 | 50 | 9249 | T_DBAWO-5 | Dogger Bank A Offshore WF 5 | Doggerbank OWF Project 1 | 138.2 | 17520 |
| 4 | 51 | 9251 | T_DBBWO-1 | Dogger Bank B Offshore WF 1 | Doggerbank OWF Project 2 | 302.4 | 17520 |
| 5 | 56 | 9260 | T_DDGNO-4 | Dudgeon Generator BMU 4 | Dudgeon Offshore Wind Ltd | 102 | 17520 |
| 6 | 59 | 9274 | T_DNLWW-1 | Dunlaw Extension | SP Renewables (UK) Limited | 29.75 | 17520 |
| 7 | 70 | 9301 | T_ENHLW-1 | Enoch Hill Wind Farm | RWE Generation UK plc | 70 | 12286 |
| 8 | 93 | 9361 | T_GRIFW-1 | Griffin Wind Farm 1 | Griffin Wind Farm Ltd | 102 | 17520 |
| 9 | 94 | 9362 | T_GRIFW-2 | Griffin Wind Farm 2 | Griffin Wind Farm Ltd | 104 | 17520 |
| 10 | 168 | 9564 | T_SANQW-1 | SANQUHAR | SANQUHAR CWCL | 32.08 | 17520 |
| 11 | 187 | 9602 | T_SOKYW-1 | South Kyle Wind Farm | South Kyle Wind Farm Limited | 426.916 | 17520 |
| 12 | 204 | 9639 | T_TKNWW-1 | Triton Knoll OSP west 1 | Triton Knoll Offshore Wind | 412 | 17520 |
| 13 | 215 | 9674 | T_WDNSO-2 | West of Duddon Sands Offshore2 | Morecambe Wind Limited | 201 | 17520 |

## Directly connected combined-cycle gas turbine

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 14 | 22 | 9190 | T_CARR-2 | Carrington Power Ltd - Unit 2 | Carrington Power Ltd | 470 | 17520 |
| 15 | 29 | 9201 | T_CNQPS-2 | T_CNQPS-2 | Uniper UK Limited | 352 | 17520 |
| 16 | 32 | 9211 | T_COSO-1 | Coryton Power Station | Coryton Energy Company Ltd | 856.186 | 17520 |
| 17 | 87 | 9350 | T_GRAI-6 | T_GRAI-6 | Uniper UK Limited | 468 | 17520 |
| 18 | 122 | 9448 | T_LAGA-1 | Langage Power Station | EP UK INVESTMENTS LIMITED | 905 | 17520 |
| 19 | 127 | 9455 | T_LBAR-1 | Little Barford main unit 1 | RWE Generation UK plc | 750 | 17520 |
| 20 | 151 | 9520 | T_PEMB-11 | Pembroke Unit 11 | RWE Generation UK plc | 475 | 17520 |
| 21 | 166 | 9560 | T_RYHPS-1 | T_RYHPS-1 | VPI Power Limited | 720.98 | 17520 |
| 22 | 170 | 9566 | T_SCCL-2 | Unit 2 | SCCL | 409.1 | 17520 |
| 23 | 171 | 9567 | T_SCCL-3 | Unit 3 | SCCL | 409.3 | 17520 |
| 24 | 180 | 9584 | T_SHBA-1 | SOUTH HUMBER BANK P/S PHASE 1 | EP UK INVESTMENTS LIMITED | 821.4 | 17520 |
| 25 | 192 | 9609 | T_STAY-4 | Staythorpe Unit 4 | RWE Generation UK plc | 464 | 17520 |
| 26 | 199 | 9621 | T_SVRP-20 | Dong Energy Severn Power Ut 20 | Severn Power Limited | 425 | 17520 |
| 27 | 211 | 9668 | T_WBURB-1 | West Burton B Unit 1 | West Burton B Limited | 470 | 17520 |
| 28 | 213 | 9670 | T_WBURB-3 | West Burton B Unit 3 | West Burton B Limited | 470 | 17520 |
