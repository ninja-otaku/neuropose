"""Smoke tests for neuropose scaffold."""

import pytest

from neuropose.pose import Skeleton, RobotJointState, PoseExtractor, SkeletonToJointMapper, DemoRecorder, BCPolicy


def test_skeleton_dataclass():
    s = Skeleton(joints={"left_wrist": (0.1, 0.2, 0.3)}, timestamp=1.0)
    assert s.joints["left_wrist"] == (0.1, 0.2, 0.3)


def test_robot_joint_state_dataclass():
    r = RobotJointState(joint_angles={"shoulder": 0.5}, timestamp=2.0)
    assert r.joint_angles["shoulder"] == 0.5


def test_pose_extractor_raises_not_implemented():
    pe = PoseExtractor()
    with pytest.raises(NotImplementedError):
        pe.extract(None)


def test_skeleton_to_joint_mapper_raises_not_implemented():
    mapper = SkeletonToJointMapper()
    with pytest.raises(NotImplementedError):
        mapper.map(Skeleton())


def test_demo_recorder_initial_state():
    rec = DemoRecorder()
    assert rec.get_demos() == []


def test_bc_policy_raises_not_implemented():
    policy = BCPolicy()
    with pytest.raises(NotImplementedError):
        policy.train([])
