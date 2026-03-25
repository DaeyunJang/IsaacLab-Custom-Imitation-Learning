# Copyright (c) 2022-2025, The Isaac Lab Project Developers (https://github.com/isaac-sim/IsaacLab/blob/main/CONTRIBUTORS.md).
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""
AUTHOR: Daeyun
DATE: 2026-03-25
SUMMARY:
Teleop-friendly lift environment configuration.
-> minimal height: 0.04 (legacy) --> 0.05

NOTE:
This code is based on the existing lift_env_cfg.py
but adapted for teleoperation with OpenXR devices.
"""

from isaaclab.managers import TerminationTermCfg as DoneTerm
from isaaclab.utils import configclass

from . import mdp
from .mdp import lift_teleop_terminations
from .lift_env_cfg import LiftEnvCfg


@configclass
class LiftTeleopEnvCfg(LiftEnvCfg):
    def __post_init__(self):
        super().__post_init__()

        # Teleop/IL friendly defaults
        self.scene.num_envs = 64
        self.scene.env_spacing = 2.5
        self.observations.policy.enable_corruption = False
        self.episode_length_s = 8.0

        # Teleop tolerance: allow slightly lower height for goal tracking
        self.rewards.object_goal_tracking.params["minimal_height"] = 0.05
        self.rewards.object_goal_tracking_fine_grained.params["minimal_height"] = 0.05

        # Teleop termination: hold near the commanded goal for a few steps
        self.terminations.object_goal_tracked_stable = DoneTerm(
            func=lift_teleop_terminations.object_goal_tracked_stable,
            params={
                "command_name": "object_pose",
                "pos_threshold": 0.05,
                "hold_steps": 20,
                "robot_cfg": mdp.SceneEntityCfg("robot"),
                "object_cfg": mdp.SceneEntityCfg("object"),
            },
        )
