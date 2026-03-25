# Copyright (c) 2022-2025, The Isaac Lab Project Developers (https://github.com/isaac-sim/IsaacLab/blob/main/CONTRIBUTORS.md).
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Teleop-specific termination helpers for the lift task."""

from __future__ import annotations

from typing import TYPE_CHECKING

import torch

from isaaclab.assets import RigidObject
from isaaclab.managers import SceneEntityCfg
from isaaclab.utils.math import combine_frame_transforms

if TYPE_CHECKING:
    from isaaclab.envs import ManagerBasedRLEnv


def object_goal_tracked_stable(
    env: "ManagerBasedRLEnv",
    command_name: str = "object_pose",
    pos_threshold: float = 0.05,
    hold_steps: int = 10,
    robot_cfg: SceneEntityCfg = SceneEntityCfg("robot"),
    object_cfg: SceneEntityCfg = SceneEntityCfg("object"),
) -> torch.Tensor:
    """Terminate when the object stays within the positional threshold for consecutive steps."""

    robot: RigidObject = env.scene[robot_cfg.name]
    obj: RigidObject = env.scene[object_cfg.name]
    command = env.command_manager.get_command(command_name)

    des_pos_b = command[:, :3]
    des_pos_w, _ = combine_frame_transforms(robot.data.root_pos_w, robot.data.root_quat_w, des_pos_b)
    distance = torch.norm(des_pos_w - obj.data.root_pos_w[:, :3], dim=1)

    close_enough = distance < pos_threshold

    counter_key = "object_goal_tracked_stable/hold_counter"
    extras = env.extras
    if counter_key not in extras:
        extras[counter_key] = torch.zeros(env.num_envs, device=obj.data.root_pos_w.device, dtype=torch.int32)
    counter = extras[counter_key]
    counter = torch.where(close_enough, counter + 1, torch.zeros_like(counter))
    extras[counter_key] = counter

    held_long_enough = counter >= hold_steps
    return held_long_enough
