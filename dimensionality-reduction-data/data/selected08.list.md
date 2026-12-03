# selected08

Drawn from `one_year_full_direct_wind_CCGT_processed.npy` for 1 September 2025 through 31 August 2026.

The source matrix has 17,520 half-hours and 226 directly connected units. A cell is the per-unit capacity factor `max(average power in MW, 0) / registered generation capacity`. Negatives are already clamped to 0. Columns whose clamped power is always below 0.1 MW are already absent, as is T_GRMO-1 because its registered generation capacity is 0.

Directly connected means `bmUnitType` `T`. Wind means `fuelType` `WIND`. Combined-cycle gas turbine means `fuelType` `CCGT`.

| Pool | Units in the source | Drawn |
|---|---:|---:|
| Directly connected wind | 176 | 14 |
| Directly connected CCGT | 50 | 15 |

The draw is without replacement inside this matrix. Each index comes from the Intel RDSEED instruction on this machine. RDSEED reads the CPU hardware entropy source. Values that would bias a remainder are discarded. There is no seed, so this draw cannot be repeated from a number. The saved column order is bmUnit ascending inside the wind block, then bmUnit ascending inside the CCGT block. Sorting does not change which units were drawn.

`column_index` is the column in `selected08.npy`. `processed_column_index` is the column in `one_year_full_direct_wind_CCGT_processed.npy`. `source_column_index` is the column in `one_year_full.npy`. `generationCapacity` is the registered generation capacity in MW.

## Directly connected wind

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 0 | 10 | 9158 | T_BEATO-3 | Beatrice Offshore WF 3 | Beatrice Offshore Windfarm Ltd | 166 | 17520 |
| 1 | 41 | 9236 | T_CRYRW-4 | Crystal Rig IV Wind Farm | Erova Energy Limited | 48.2 | 15024 |
| 2 | 42 | 9237 | T_CUMHW-1 | Cumberhead wind energy limited | Uniper UK Limited | 52 | 17520 |
| 3 | 48 | 9247 | T_DBAWO-3 | Dogger Bank A Offshore WF 3 | Doggerbank OWF Project 1 | 302.8 | 17520 |
| 4 | 52 | 9253 | T_DBBWO-3 | Dogger Bank B Offshore WF 3 | Doggerbank OWF Project 2 | 302.3 | 17520 |
| 5 | 78 | 9332 | T_GANW-22 | Galloper OSP 22 | Galloper Offshore WindFarm Ltd | 385.82 | 17520 |
| 6 | 81 | 9339 | T_GLWSW-1 | Galawhistle Wind Farm | GALAWHISTLE WIND FARM | 55.2 | 17520 |
| 7 | 98 | 9369 | T_GYMR-28 | GyM OSPW 28 | Gwynt y Mor Offshore Wind Farm | 148 | 17520 |
| 8 | 107 | 9397 | T_HOWBO-1 | HORNSEA_WF_2A | Breesea Limited | 440 | 17520 |
| 9 | 114 | 9422 | T_KENNW-1 | Kennoxhead Wind Farm | Kennoxhead Wind Farm Limited | 60 | 17520 |
| 10 | 123 | 9451 | T_LARYW-1 | London Array BMU1 | London Array Limited | 171 | 17520 |
| 11 | 184 | 9597 | T_SOFOW-11 | Sofia Offshore Wind BMU 1 | Sofia Offshore Wind Farm Ltd | 457 | 13054 |
| 12 | 185 | 9598 | T_SOFOW-12 | Sofia Offshore Wind BMU 2 | Sofia Offshore Wind Farm Ltd | 457 | 13054 |
| 13 | 206 | 9649 | T_TWSHW-1 | Twenty Shilling Wind Farm | Twentyshilling Limited | 37.8 | 17520 |

## Directly connected combined-cycle gas turbine

| column_index | processed_column_index | source_column_index | bmUnit | bmUnitName | leadPartyName | generationCapacity | n_observations |
|---:|---:|---:|---|---|---|---:|---:|
| 14 | 23 | 9192 | T_CDCL-1 | T_CDCL-1 | Uniper UK Limited | 445 | 17520 |
| 15 | 28 | 9200 | T_CNQPS-1 | T_CNQPS-1 | Uniper UK Limited | 351.162 | 17520 |
| 16 | 58 | 9264 | T_DIDCB6 | Didcot B main unit 6 | RWE Generation UK plc | 720 | 17520 |
| 17 | 69 | 9296 | T_EECL-1 | Enfield Energy Centre Ltd BMU1 | Uniper UK Limited | 444 | 17520 |
| 18 | 88 | 9351 | T_GRAI-7 | T_GRAI-7 | Uniper UK Limited | 468 | 17520 |
| 19 | 112 | 9418 | T_KEAD-1 | KGL CCGT 1 | Keadby Generation Limited | 764 | 17520 |
| 20 | 132 | 9475 | T_MEDP-1 | Medway Power | Medway Power Ltd | 750 | 17520 |
| 21 | 152 | 9521 | T_PEMB-21 | Pembroke Unit 21 | RWE Generation UK plc | 475 | 17520 |
| 22 | 169 | 9565 | T_SCCL-1 | Unit 1 | SCCL | 408.2 | 17520 |
| 23 | 170 | 9566 | T_SCCL-2 | Unit 2 | SCCL | 409.1 | 17520 |
| 24 | 189 | 9606 | T_STAY-1 | Staythorpe Unit 1 | RWE Generation UK plc | 464 | 17520 |
| 25 | 190 | 9607 | T_STAY-2 | Staythorpe Unit 2 | RWE Generation UK plc | 464 | 17520 |
| 26 | 199 | 9621 | T_SVRP-20 | Dong Energy Severn Power Ut 20 | Severn Power Limited | 425 | 17520 |
| 27 | 211 | 9668 | T_WBURB-1 | West Burton B Unit 1 | West Burton B Limited | 470 | 17520 |
| 28 | 212 | 9669 | T_WBURB-2 | West Burton B Unit 2 | West Burton B Limited | 470 | 17520 |
