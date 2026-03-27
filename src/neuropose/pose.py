"""Pose extraction and skeleton mapping stubs for neuropose."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Skeleton:
    """Represents a human skeleton as a dict of joint -> (x, y, z)."""

    joints: dict[str, tuple[float, float, float]] = field(default_factory=dict)
    timestamp: float = 0.0


@dataclass
class RobotJointState:
    """Target joint angles for a robot arm/body."""

    joint_angles: dict[str, float] = field(default_factory=dict)
    timestamp: float = 0.0


class PoseExtractor:
    """Extracts human skeleton from webcam frames using MediaPipe.

    NOTE: Full implementation requires MediaPipe + OpenCV.
    Scaffold ready for contributors.
    """

    def extract(self, frame: object) -> Skeleton:  # frame: np.ndarray in practice
        """Extract skeleton from a single video frame.

        Args:
            frame: BGR image frame from webcam.

        Returns:
            Skeleton with joint positions.
        """
        raise NotImplementedError("PoseExtractor requires MediaPipe.")


class SkeletonToJointMapper:
    """Maps human skeleton joint positions to robot joint angles.

    NOTE: Mapping is robot-model-specific. Full implementation requires ROS2.
    """

    def map(self, skeleton: Skeleton) -> RobotJointState:
        """Convert skeleton to robot joint angles.

        Args:
            skeleton: Human skeleton from PoseExtractor.

        Returns:
            RobotJointState with target angles for the robot.
        """
        raise NotImplementedError("SkeletonToJointMapper requires ROS2 robot model.")


class DemoRecorder:
    """Records imitation learning demonstrations from webcam.

    NOTE: Requires MediaPipe + ROS2.
    """

    def __init__(self) -> None:
        self._demos: list[list[tuple[Skeleton, RobotJointState]]] = []

    def record(self, duration_s: float = 10.0) -> None:
        """Record a demonstration episode."""
        raise NotImplementedError("DemoRecorder requires MediaPipe + ROS2.")

    def get_demos(self) -> list[list[tuple[Skeleton, RobotJointState]]]:
        """Return all recorded demonstrations."""
        return self._demos


class BCPolicy:
    """Behavioral cloning policy trained on demonstrations.

    NOTE: Full implementation requires PyTorch. Scaffold ready.
    """

    def __init__(self) -> None:
        self._trained = False

    def train(self, demos: list[list[tuple[Skeleton, RobotJointState]]]) -> None:
        """Train the BC policy on demonstrations."""
        raise NotImplementedError("BCPolicy.train() requires PyTorch.")

    def predict(self, skeleton: Skeleton) -> RobotJointState:
        """Predict robot joint state from current skeleton."""
        raise NotImplementedError("BCPolicy.predict() requires a trained model.")
