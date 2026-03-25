# IsaacLab-Custom-Imitation-Learning

Custom modules and scripts for building imitation learning pipelines in Isaac Lab with custom environments and custom robots, including VR-based teleoperation using Meta Quest 3(3S) hand tracking.
---

## Overview

This repository provides additional components for extending Isaac Lab:

- Custom environments
- Custom robot configurations
- Teleoperation-based demonstration collection
- Imitation learning workflow

Teleoperation was tested using **Meta Quest 3 hand tracking**.

---

## Features

- Custom Isaac Lab environments
- Custom robot integration
- Hand-tracking-based teleoperation
- Demonstration dataset collection
- Imitation learning pipeline support

---

## Hardware (Tested Setup)
- **HMD**: Meta Quest 3 (3S)
- **Tracking**: Hand Tracking (OpenXR)
- **Connection**: openXR (Meta Horizon Link)

## Environments

### ⚠️ Important

This repository modifies internal Isaac Lab scripts.
Some steps may break depending on the Isaac Lab version.

Tested version:
- WINDOWS 11 (works on Linux using another devices-keyboard, spacemouse, or CloudXR)
- Isaac Lab 2.3.0


## File Placement
Copy the files from this repository into your Isaac Lab directory.

### Sources (Tasks)

This repository provides task-related files under:

`sources/{workflow_type}/{operation_type}/{task_name}`

You should copy these files into the Isaac Lab source directory:

`IsaacLab/source/isaaclab_tasks/isaaclab_tasks/`

---

📁 Example structure

```text
sources/
└── manager_based/
    └── manipulation/
        └── lift/
            ├── config/
            │   └── franka/
            ├── mdp/
            │   ├── lift_teleop_events.py
            │   └── lift_teleop_terminations.py
            └── lift_teleop_env_cfg.py
```

### Devices (Teleoperation) - T.B.D

🚧 This feature will be implemented later using TCP-based data streaming.

Target directory:
`IsaacLab/source/isaaclab/isaaclab/devices/custom/`

### Retargeters - T.B.D

🚧 Custom retargeters will be added here in the future.

Target directory:
`IsaacLab/source/isaaclab/isaaclab/devices/custom/retargeters/`


### Teleoperation Setup (XR Required)
If you are using a VR device (Meta Quest), follow these steps:

1️⃣ Enable XR mode

- Open:
  `scripts/environments/teleoperation/teleop_se3_agent.py`
- Find:
  `teleoperation_active`
- Set:
  `teleoperation_active = True`

---

2️⃣ Enable recording with XR

- Open:
  `scripts/tools/record_demos.py`
- Find:
  `running_recording_instance`
- Replace with:
  `running_recording_instance = True`
  or
  `running_recording_instance = args_cli.xr`

---

3️⃣ Add reset key binding

- Open:
  `scripts/environments/teleoperation/teleop_se3_agent.py`
- Find the keyboard input section
- Insert code from:
  `record_demos_addition_snippet.py`

(If errors occur, check your Python environment dependencies)

```
isaaclab.bat -p scripts/environments/teleoperation/teleop_se3_agent.py --task Isaac-Lift-Mustard-Franka-IK-Abs-v0 --teleop_device handtracking --device cuda
```

### Record demonstrations

```
isaaclab.bat -p scripts/tools/record_demos.py --task Isaac-Lift-Mustard-Franka-IK-Abs-v0 --device cuda --teleop_device handtracking --dataset_file ./datasets/Isaac-Lift-Mustard-Franka-IK-Abs-vo/dataset.hdf5 --num_demos 10
```

---

## Notes

- Update import paths after copying files  
- Ensure OpenXR is properly configured  
- Verify hand tracking input is working before teleoperation  

---

## License

MIT License