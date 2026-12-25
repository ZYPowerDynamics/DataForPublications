# Modular PINN architecture and hyperparameters

| Parameter | Value |
| --- | --- |
| Hidden layers per branch | 4 |
| Hidden layer widths | 1024, 1024, 512, 256 |
| Hidden layer activation | ReLU |
| Channel encoding | One-hot encoding for *dd*, *dq*, *qd*, and *qq* |
| Optimizer | Adam |
| Initial learning rate (global-pole branch) | 3 × 10⁻⁴ |
| Initial learning rate (local-residue branches) | 1 × 10⁻³ |
| Learning rate scheduler | `ReduceLROnPlateau` |
| Learning rate decay factor | 0.5 |
| Scheduler patience | 10 epochs |
| Gradient clipping threshold (global L2 norm) | 5.0 |
| Batch size | 64 step-response curves |
| Maximum training epochs | 800 for the 1-SG-2-IBR system and 500 for the other two systems |
