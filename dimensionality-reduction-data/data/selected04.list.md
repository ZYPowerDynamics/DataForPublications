# selected04

Drawn from `one_year_full_direct_wind_CCGT_processed.npy` for 1 September 2025 through 31 August 2026.

The source matrix has 17,520 half-hours and 226 directly connected units. A cell is the per-unit capacity factor `max(average power in MW, 0) / registered generation capacity`. Negatives are already clamped to 0. Columns whose clamped power is always below 0.1 MW are already absent, as is T_GRMO-1 because its registered generation capacity is 0.

Directly connected means `bmUnitType` `T`. Wind means `fuelType` `WIND`. Combined-cycle gas turbine means `fuelType` `CCGT`.

| Pool | Units in the source | Drawn |
|---|---:|---:|
| Directly connected wind | 176 | 14 |
| Directly connected CCGT | 50 | 15 |

The draw is without replacement inside this matrix. Each index comes from the Intel RDSEED instruction on this machine. RDSEED reads the CPU hardware entropy source. Values that would bias a remainder are discarded. There is no seed, so this draw cannot be repeated from a number. The saved column order is bmUnit ascending inside the wind block, then bmUnit ascending inside the CCGT block. Sorting does not change which units were drawn.

`column_index` is the column in `selected04.npy`. `processed_column_index` is the column in `one_year_full_direct_wind_CCGT_processed.npy`. `source_column_index` is the column in `one_year_full.npy`. `generationCapacity` is the registered generation capacity in MW.

## Directly connected wind

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 0 | 6 | 9149 | T_ARCHW-1 | Arecleoch | SP Renewables (UK) Limited | 114 | 17520 |
| 1 | 26 | 9196 | T_CLDNW-1 | Clyde North | Clyde Windfarm (Scotland) Ltd | 200 | 17520 |
| 2 | 68 | 9295 | T_EDINW-1 | Edinbane Windfarm | Vattenfall Wind Power Ltd | 41.4 | 17520 |
| 3 | 70 | 9301 | T_ENHLW-1 | Enoch Hill Wind Farm | RWE Generation UK plc | 70 | 12286 |
| 4 | 76 | 9330 | T_GANW-11 | Galloper OSP 11 | Galloper Offshore WindFarm Ltd | 88 | 17520 |
| 5 | 86 | 9348 | T_GORDW-2 | Gordonbush WF Extension | SSE Generation Ltd | 58.733 | 17520 |
| 6 | 103 | 9392 | T_HMGTO-2 | Humber Offshore Wind Farm BMU2 | RWE Renewables UK Humber Wind | 111 | 17520 |
| 7 | 110 | 9402 | T_HRSTW-1 | Harestanes | SP Renewables (UK) Limited | 142.3 | 17520 |
| 8 | 131 | 9467 | T_LNCSW-2 | Lincs wind farm offshore BMU2 | Lincs Wind Farm Ltd | 150 | 17520 |
| 9 | 145 | 9503 | T_NNGAO-1 | Neart Na Gaiothe WF 1 | Neart Na Gaoithe Offshore Wind | 224 | 17520 |
| 10 | 174 | 9578 | T_SGRWO-1 | Seagreen1 Offshore WF 1 | Seagreen Wind Energy Limited | 358 | 17520 |
| 11 | 186 | 9599 | T_SOFOW-21 | Sofia Offshore Wind BMU 3 | Sofia Offshore Wind Farm Ltd | 457 | 13054 |
| 12 | 187 | 9602 | T_SOKYW-1 | South Kyle Wind Farm | South Kyle Wind Farm Limited | 426.916 | 17520 |
| 13 | 220 | 9684 | T_WISTW-2 | Brockloch Rig 2 WF Exp A | BROCKLOCH RIG WINDFARM LTD | 61.5 | 17520 |

## Directly connected combined-cycle gas turbine

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 14 | 21 | 9189 | T_CARR-1 | Carrington Power Ltd - Unit 1 | Carrington Power Ltd | 470 | 17520 |
| 15 | 22 | 9190 | T_CARR-2 | Carrington Power Ltd - Unit 2 | Carrington Power Ltd | 470 | 17520 |
| 16 | 28 | 9200 | T_CNQPS-1 | T_CNQPS-1 | Uniper UK Limited | 351.162 | 17520 |
| 17 | 29 | 9201 | T_CNQPS-2 | T_CNQPS-2 | Uniper UK Limited | 352 | 17520 |
| 18 | 57 | 9263 | T_DIDCB5 | Didcot B main unit 5 | RWE Generation UK plc | 770 | 17520 |
| 19 | 58 | 9264 | T_DIDCB6 | Didcot B main unit 6 | RWE Generation UK plc | 720 | 17520 |
| 20 | 127 | 9455 | T_LBAR-1 | Little Barford main unit 1 | RWE Generation UK plc | 750 | 17520 |
| 21 | 155 | 9524 | T_PEMB-51 | Pembroke Unit 51 | RWE Generation UK plc | 475 | 17520 |
| 22 | 166 | 9560 | T_RYHPS-1 | T_RYHPS-1 | VPI Power Limited | 720.98 | 17520 |
| 23 | 169 | 9565 | T_SCCL-1 | Unit 1 | SCCL | 408.2 | 17520 |
| 24 | 172 | 9569 | T_SEAB-1 | Seabank Power Module | Seabank Power Limited | 830 | 17520 |
| 25 | 189 | 9606 | T_STAY-1 | Staythorpe Unit 1 | RWE Generation UK plc | 464 | 17520 |
| 26 | 190 | 9607 | T_STAY-2 | Staythorpe Unit 2 | RWE Generation UK plc | 464 | 17520 |
| 27 | 192 | 9609 | T_STAY-4 | Staythorpe Unit 4 | RWE Generation UK plc | 464 | 17520 |
| 28 | 198 | 9620 | T_SVRP-10 | Dong Energy Severn Power Ut 10 | Severn Power Limited | 425 | 17520 |
