# selected09

Drawn from `one_year_full_direct_wind_CCGT_processed.npy` for 1 September 2025 through 31 August 2026.

The source matrix has 17,520 half-hours and 226 directly connected units. A cell is the per-unit capacity factor `max(average power in MW, 0) / registered generation capacity`. Negatives are already clamped to 0. Columns whose clamped power is always below 0.1 MW are already absent, as is T_GRMO-1 because its registered generation capacity is 0.

Directly connected means `bmUnitType` `T`. Wind means `fuelType` `WIND`. Combined-cycle gas turbine means `fuelType` `CCGT`.

| Pool | Units in the source | Drawn |
|---|---:|---:|
| Directly connected wind | 176 | 14 |
| Directly connected CCGT | 50 | 15 |

The draw is without replacement inside this matrix. Each index comes from the Intel RDSEED instruction on this machine. RDSEED reads the CPU hardware entropy source. Values that would bias a remainder are discarded. There is no seed, so this draw cannot be repeated from a number. The saved column order is bmUnit ascending inside the wind block, then bmUnit ascending inside the CCGT block. Sorting does not change which units were drawn.

`column_index` is the column in `selected09.npy`. `processed_column_index` is the column in `one_year_full_direct_wind_CCGT_processed.npy`. `source_column_index` is the column in `one_year_full.npy`. `generationCapacity` is the registered generation capacity in MW.

## Directly connected wind

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 0 | 4 | 9147 | T_AKGLW-3 | AIKENGALL2A-W | AIK2A Sustainable Energy Ltd | 163.4 | 17520 |
| 1 | 13 | 9161 | T_BENBW-1 | Benbrack WF | Benbrack Wind Farm Limited | 67 | 17520 |
| 2 | 37 | 9225 | T_CRGHW-1 | Carraig Gheal Wind Farm | Statkraft Markets Gmbh | 46 | 17520 |
| 3 | 48 | 9247 | T_DBAWO-3 | Dogger Bank A Offshore WF 3 | Doggerbank OWF Project 1 | 302.8 | 17520 |
| 4 | 55 | 9259 | T_DDGNO-3 | Dudgeon Generator BMU 3 | Dudgeon Offshore Wind Ltd | 102 | 17520 |
| 5 | 70 | 9301 | T_ENHLW-1 | Enoch Hill Wind Farm | RWE Generation UK plc | 70 | 12286 |
| 6 | 86 | 9348 | T_GORDW-2 | Gordonbush WF Extension | SSE Generation Ltd | 58.733 | 17520 |
| 7 | 104 | 9394 | T_HOWAO-1 | HORNSEA_1A | Hornsea 1 Limited | 400 | 17520 |
| 8 | 120 | 9444 | T_KTHLW-1 | KEITH HILL WINDFARM | Statkraft Markets Gmbh | 4.54 | 17520 |
| 9 | 121 | 9447 | T_KYPEW-1 | KYPE MUIR EXT WIND FARM | Kype Extension Wind Farm Ltd | 67 | 17520 |
| 10 | 159 | 9548 | T_RCBKO-1 | RACE_BANK_Z01 | Race Bank Wind Farm Ltd | 284 | 17520 |
| 11 | 175 | 9579 | T_SGRWO-2 | Seagreen1 Offshore WF 2 | Seagreen Wind Energy Limited | 220 | 17520 |
| 12 | 178 | 9582 | T_SGRWO-5 | Seagreen1 Offshore WF 5 | Seagreen Wind Energy Limited | 300 | 17520 |
| 13 | 219 | 9678 | T_WHILW-2 | Whitelee Extension | SP Renewables (UK) Limited | 206 | 17520 |

## Directly connected combined-cycle gas turbine

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 14 | 21 | 9189 | T_CARR-1 | Carrington Power Ltd - Unit 1 | Carrington Power Ltd | 470 | 17520 |
| 15 | 28 | 9200 | T_CNQPS-1 | T_CNQPS-1 | Uniper UK Limited | 351.162 | 17520 |
| 16 | 31 | 9203 | T_CNQPS-4 | T_CNQPS-4 | Uniper UK Limited | 356 | 17520 |
| 17 | 57 | 9263 | T_DIDCB5 | Didcot B main unit 5 | RWE Generation UK plc | 770 | 17520 |
| 18 | 69 | 9296 | T_EECL-1 | Enfield Energy Centre Ltd BMU1 | Uniper UK Limited | 444 | 17520 |
| 19 | 113 | 9419 | T_KEAD-2 | Keadby-2 Main | Keadby Generation Limited | 890 | 17520 |
| 20 | 132 | 9475 | T_MEDP-1 | Medway Power | Medway Power Ltd | 750 | 17520 |
| 21 | 151 | 9520 | T_PEMB-11 | Pembroke Unit 11 | RWE Generation UK plc | 475 | 17520 |
| 22 | 155 | 9524 | T_PEMB-51 | Pembroke Unit 51 | RWE Generation UK plc | 475 | 17520 |
| 23 | 166 | 9560 | T_RYHPS-1 | T_RYHPS-1 | VPI Power Limited | 720.98 | 17520 |
| 24 | 169 | 9565 | T_SCCL-1 | Unit 1 | SCCL | 408.2 | 17520 |
| 25 | 170 | 9566 | T_SCCL-2 | Unit 2 | SCCL | 409.1 | 17520 |
| 26 | 190 | 9607 | T_STAY-2 | Staythorpe Unit 2 | RWE Generation UK plc | 464 | 17520 |
| 27 | 198 | 9620 | T_SVRP-10 | Dong Energy Severn Power Ut 10 | Severn Power Limited | 425 | 17520 |
| 28 | 212 | 9669 | T_WBURB-2 | West Burton B Unit 2 | West Burton B Limited | 470 | 17520 |
