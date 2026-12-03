# selected02

Drawn from `one_year_full_direct_wind_CCGT_processed.npy` for 1 September 2025 through 31 August 2026.

The source matrix has 17,520 half-hours and 226 directly connected units. A cell is the per-unit capacity factor `max(average power in MW, 0) / registered generation capacity`. Negatives are already clamped to 0. Columns whose clamped power is always below 0.1 MW are already absent, as is T_GRMO-1 because its registered generation capacity is 0.

Directly connected means `bmUnitType` `T`. Wind means `fuelType` `WIND`. Combined-cycle gas turbine means `fuelType` `CCGT`.

| Pool | Units in the source | Drawn |
|---|---:|---:|
| Directly connected wind | 176 | 14 |
| Directly connected CCGT | 50 | 15 |

The draw is without replacement inside this matrix. Each index comes from the Intel RDSEED instruction on this machine. RDSEED reads the CPU hardware entropy source. Values that would bias a remainder are discarded. There is no seed, so this draw cannot be repeated from a number. The saved column order is bmUnit ascending inside the wind block, then bmUnit ascending inside the CCGT block. Sorting does not change which units were drawn.

`column_index` is the column in `selected02.npy`. `processed_column_index` is the column in `one_year_full_direct_wind_CCGT_processed.npy`. `source_column_index` is the column in `one_year_full.npy`. `generationCapacity` is the registered generation capacity in MW.

## Directly connected wind

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 0 | 6 | 9149 | T_ARCHW-1 | Arecleoch | SP Renewables (UK) Limited | 114 | 17520 |
| 1 | 9 | 9157 | T_BEATO-2 | Beatrice Offshore WF 2 | Beatrice Offshore Windfarm Ltd | 166 | 17520 |
| 2 | 17 | 9172 | T_BLLA-2 | Black Law Windfarm Extension | SP Renewables (UK) Limited | 69 | 17520 |
| 3 | 63 | 9287 | T_DRSLW-1 | Dersalloch Windfarm | SP Renewables (UK) Limited | 70.9 | 17520 |
| 4 | 79 | 9333 | T_GANW-24 | Galloper OSP 24 | Galloper Offshore WindFarm Ltd | 88 | 17520 |
| 5 | 85 | 9347 | T_GORDW-1 | Gordon Bush | SSE Generation Ltd | 86.764 | 17520 |
| 6 | 91 | 9359 | T_GRGBW-2 | Greater Gabbard Module 2 | Greater Gabbard Offshore Winds | 167 | 17520 |
| 7 | 109 | 9399 | T_HOWBO-3 | HORNSEA_WF_2C | Soundmark Wind Limited | 440 | 17520 |
| 8 | 128 | 9458 | T_LCLTW-1 | Lochluichart Windfarm | Eneco Energy Trade | 69 | 17520 |
| 9 | 139 | 9491 | T_MOWWO-1 | Moray West OWF1 | Moray Offshore Wind West Ltd | 215 | 17520 |
| 10 | 162 | 9553 | T_RMPNO-2 | Rampion Offshore Wind BMU 2 | Rampion Offshore Windfarm Ltd | 200.1 | 17520 |
| 11 | 165 | 9556 | T_RRWW-1 | T_RRWW-1 | RWE Renewables UK Robin Rigg | 90.838 | 17520 |
| 12 | 168 | 9564 | T_SANQW-1 | SANQUHAR | SANQUHAR CWCL | 32.08 | 17520 |
| 13 | 223 | 9687 | T_WLNYO-4 | WALNEY_4 | Walney Extension Ltd | 330 | 17520 |

## Directly connected combined-cycle gas turbine

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 14 | 22 | 9190 | T_CARR-2 | Carrington Power Ltd - Unit 2 | Carrington Power Ltd | 470 | 17520 |
| 15 | 45 | 9243 | T_DAMC-1 | Damhead Creek Ltd. | VPI Power Limited | 820 | 17520 |
| 16 | 58 | 9264 | T_DIDCB6 | Didcot B main unit 6 | RWE Generation UK plc | 720 | 17520 |
| 17 | 88 | 9351 | T_GRAI-7 | T_GRAI-7 | Uniper UK Limited | 468 | 17520 |
| 18 | 116 | 9425 | T_KILLPG-1 | T_KILLPG-1 | Uniper UK Limited | 311 | 17520 |
| 19 | 122 | 9448 | T_LAGA-1 | Langage Power Station | EP UK INVESTMENTS LIMITED | 905 | 17520 |
| 20 | 153 | 9522 | T_PEMB-31 | Pembroke Unit 31 | RWE Generation UK plc | 475 | 17520 |
| 21 | 155 | 9524 | T_PEMB-51 | Pembroke Unit 51 | RWE Generation UK plc | 475 | 17520 |
| 22 | 169 | 9565 | T_SCCL-1 | Unit 1 | SCCL | 408.2 | 17520 |
| 23 | 173 | 9570 | T_SEAB-2 | Seabank Power Module 2 | Seabank Power Limited | 406 | 17520 |
| 24 | 180 | 9584 | T_SHBA-1 | SOUTH HUMBER BANK P/S PHASE 1 | EP UK INVESTMENTS LIMITED | 821.4 | 17520 |
| 25 | 181 | 9585 | T_SHBA-2 | SOUTH HUMBER BANK P/S PHASE 2 | EP UK INVESTMENTS LIMITED | 580 | 17520 |
| 26 | 192 | 9609 | T_STAY-4 | Staythorpe Unit 4 | RWE Generation UK plc | 464 | 17520 |
| 27 | 198 | 9620 | T_SVRP-10 | Dong Energy Severn Power Ut 10 | Severn Power Limited | 425 | 17520 |
| 28 | 199 | 9621 | T_SVRP-20 | Dong Energy Severn Power Ut 20 | Severn Power Limited | 425 | 17520 |
