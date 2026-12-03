# selected05

Drawn from `one_year_full_direct_wind_CCGT_processed.npy` for 1 September 2025 through 31 August 2026.

The source matrix has 17,520 half-hours and 226 directly connected units. A cell is the per-unit capacity factor `max(average power in MW, 0) / registered generation capacity`. Negatives are already clamped to 0. Columns whose clamped power is always below 0.1 MW are already absent, as is T_GRMO-1 because its registered generation capacity is 0.

Directly connected means `bmUnitType` `T`. Wind means `fuelType` `WIND`. Combined-cycle gas turbine means `fuelType` `CCGT`.

| Pool | Units in the source | Drawn |
|---|---:|---:|
| Directly connected wind | 176 | 14 |
| Directly connected CCGT | 50 | 15 |

The draw is without replacement inside this matrix. Each index comes from the Intel RDSEED instruction on this machine. RDSEED reads the CPU hardware entropy source. Values that would bias a remainder are discarded. There is no seed, so this draw cannot be repeated from a number. The saved column order is bmUnit ascending inside the wind block, then bmUnit ascending inside the CCGT block. Sorting does not change which units were drawn.

`column_index` is the column in `selected05.npy`. `processed_column_index` is the column in `one_year_full_direct_wind_CCGT_processed.npy`. `source_column_index` is the column in `one_year_full.npy`. `generationCapacity` is the registered generation capacity in MW.

## Directly connected wind

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 0 | 1 | 9144 | T_ACHRW-1 | AChruach Wind Farm | Mobius Renewables Gen. (GB2 | 42.6 | 17520 |
| 1 | 33 | 9212 | T_COUWW-1 | Cour Wind Farm | Cour Wind farm (Scotland) Ltd | 20.5 | 17520 |
| 2 | 41 | 9236 | T_CRYRW-4 | Crystal Rig IV Wind Farm | Erova Energy Limited | 48.2 | 15024 |
| 3 | 46 | 9245 | T_DBAWO-1 | Dogger Bank A Offshore WF 1 | Doggerbank OWF Project 1 | 302.4 | 17520 |
| 4 | 85 | 9347 | T_GORDW-1 | Gordon Bush | SSE Generation Ltd | 86.764 | 17520 |
| 5 | 86 | 9348 | T_GORDW-2 | Gordonbush WF Extension | SSE Generation Ltd | 58.733 | 17520 |
| 6 | 91 | 9359 | T_GRGBW-2 | Greater Gabbard Module 2 | Greater Gabbard Offshore Winds | 167 | 17520 |
| 7 | 110 | 9402 | T_HRSTW-1 | Harestanes | SP Renewables (UK) Limited | 142.3 | 17520 |
| 8 | 129 | 9459 | T_LIMKW-1 | Limekiln Wind Farm | Limekiln Extension Ltd | 106 | 17520 |
| 9 | 130 | 9466 | T_LNCSW-1 | Lincs wind farm offshore BMU1 | Lincs Wind Farm Ltd | 150 | 17520 |
| 10 | 142 | 9494 | T_MOWWO-4 | Moray West OWF4 | Moray Offshore Wind West Ltd | 287 | 17520 |
| 11 | 156 | 9526 | T_PGBIW-1 | Pogbie WF | EDF Energy Customers Limited | 10 | 17520 |
| 12 | 214 | 9673 | T_WDNSO-1 | West of Duddon Sands Offshore1 | Morecambe Wind Limited | 197 | 17520 |
| 13 | 215 | 9674 | T_WDNSO-2 | West of Duddon Sands Offshore2 | Morecambe Wind Limited | 201 | 17520 |

## Directly connected combined-cycle gas turbine

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 14 | 32 | 9211 | T_COSO-1 | Coryton Power Station | Coryton Energy Company Ltd | 856.186 | 17520 |
| 15 | 45 | 9243 | T_DAMC-1 | Damhead Creek Ltd. | VPI Power Limited | 820 | 17520 |
| 16 | 58 | 9264 | T_DIDCB6 | Didcot B main unit 6 | RWE Generation UK plc | 720 | 17520 |
| 17 | 69 | 9296 | T_EECL-1 | Enfield Energy Centre Ltd BMU1 | Uniper UK Limited | 444 | 17520 |
| 18 | 112 | 9418 | T_KEAD-1 | KGL CCGT 1 | Keadby Generation Limited | 764 | 17520 |
| 19 | 122 | 9448 | T_LAGA-1 | Langage Power Station | EP UK INVESTMENTS LIMITED | 905 | 17520 |
| 20 | 132 | 9475 | T_MEDP-1 | Medway Power | Medway Power Ltd | 750 | 17520 |
| 21 | 143 | 9495 | T_MRWD-1 | Marchwood Power Ltd | Marchwood Power Limited | 920 | 17520 |
| 22 | 155 | 9524 | T_PEMB-51 | Pembroke Unit 51 | RWE Generation UK plc | 475 | 17520 |
| 23 | 171 | 9567 | T_SCCL-3 | Unit 3 | SCCL | 409.3 | 17520 |
| 24 | 173 | 9570 | T_SEAB-2 | Seabank Power Module 2 | Seabank Power Limited | 406 | 17520 |
| 25 | 181 | 9585 | T_SHBA-2 | SOUTH HUMBER BANK P/S PHASE 2 | EP UK INVESTMENTS LIMITED | 580 | 17520 |
| 26 | 190 | 9607 | T_STAY-2 | Staythorpe Unit 2 | RWE Generation UK plc | 464 | 17520 |
| 27 | 211 | 9668 | T_WBURB-1 | West Burton B Unit 1 | West Burton B Limited | 470 | 17520 |
| 28 | 213 | 9670 | T_WBURB-3 | West Burton B Unit 3 | West Burton B Limited | 470 | 17520 |
