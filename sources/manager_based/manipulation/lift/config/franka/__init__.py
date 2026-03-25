# Copyright (c) 2022-2025, The Isaac Lab Project Developers (https://github.com/isaac-sim/IsaacLab/blob/main/CONTRIBUTORS.md).
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause
import gymnasium as gym
import os

from . import agents


from . import (
    agents,
    lift_ik_abs_ycb_env_cfg,
)

# Daeyun - registering YCB pitcher lift env with IK-Abs control
gym.register(
    id="Isaac-Lift-Mustard-Franka-IK-Abs-v0",
    entry_point="isaaclab.envs:ManagerBasedRLEnv",
    kwargs={
        "env_cfg_entry_point": lift_ik_abs_ycb_env_cfg.FrankaMustardLiftTeleopEnvCfg,
        "robomimic_bc_cfg_entry_point": os.path.join(agents.__path__[0], "robomimic/bc_rnn_low_dim.json"),
    },
    disable_env_checker=True,
)
gym.register(
    id="Isaac-Lift-Tomato-Soup-Franka-IK-Abs-v0",
    entry_point="isaaclab.envs:ManagerBasedRLEnv",
    kwargs={
        "env_cfg_entry_point": lift_ik_abs_ycb_env_cfg.FrankaTomatoSoupLiftTeleopEnvCfg,
        "robomimic_bc_cfg_entry_point": os.path.join(agents.__path__[0], "robomimic/bc_rnn_low_dim.json"),
    },
    disable_env_checker=True,
)
# Daeyun - end of registering YCB pitcher lift env with IK-Abs control