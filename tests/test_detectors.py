"""Rep counting and angle tests using fake MediaPipe landmarks (no camera needed)."""
from dataclasses import dataclass

import pytest

from core.base_exercise import BaseExercise
from detectors.pushup import PushUpDetector
from detectors.squat import SquatDetector


@dataclass
class Point:
    x: float
    y: float
    visibility: float = 0.99


def body(**points):
    """33 landmarks (MediaPipe's full body) with the given ones overridden."""
    landmarks = [Point(0.5, 0.5) for _ in range(33)]
    for index, value in points.items():
        landmarks[int(index.lstrip("p"))] = value
    return landmarks


class _Angle(BaseExercise):
    def process(self, landmarks):
        return {}

    def reset(self):
        pass


@pytest.mark.parametrize(
    "a, b, c, expected",
    [
        ((0, 1), (0, 0), (1, 0), 90),
        ((-1, 0), (0, 0), (1, 0), 180),
        ((1, 1), (0, 0), (1, 0), 45),
    ],
)
def test_calculate_angle(a, b, c, expected):
    assert _Angle().calculate_angle(a, b, c) == pytest.approx(expected)


def test_angle_with_overlapping_points_is_zero():
    assert _Angle().calculate_angle((0, 0), (0, 0), (1, 1)) == 0.0


# ---------- Squats (left leg: hip 23, knee 25, ankle 27, shoulder 11) ----------

def squat_frame(knee_angle_deg: str, visibility: float = 0.99):
    hip, knee = Point(0.5, 0.5, visibility), Point(0.5, 0.7, visibility)
    ankle = Point(0.5, 0.9, visibility) if knee_angle_deg == "standing" else Point(0.7, 0.7, visibility)
    return body(p11=Point(0.5, 0.3, visibility), p23=hip, p25=knee, p27=ankle,
                p24=Point(0.5, 0.5, 0.1), p26=Point(0.5, 0.7, 0.1), p28=Point(0.5, 0.9, 0.1))


def test_squat_counts_full_reps():
    squat = SquatDetector()
    for _ in range(2):
        squat.process(squat_frame("standing"))
        result = squat.process(squat_frame("deep"))
        assert result["depth_status"] == "GOOD DEPTH"
        result = squat.process(squat_frame("standing"))
    assert result["reps"] == 2


def test_squat_without_going_down_is_not_a_rep():
    squat = SquatDetector()
    for _ in range(5):
        result = squat.process(squat_frame("standing"))
    assert result["reps"] == 0


def test_squat_ignores_frames_where_the_legs_are_hidden():
    squat = SquatDetector()
    squat.process(squat_frame("deep", visibility=0.2))
    result = squat.process(squat_frame("standing", visibility=0.2))
    assert result["reps"] == 0


def test_reset_clears_the_count():
    squat = SquatDetector()
    squat.process(squat_frame("deep"))
    squat.process(squat_frame("standing"))
    squat.reset()
    assert squat.reps == 0 and squat.stage is None


# ---------- Push-ups (left arm: shoulder 11, elbow 13, wrist 15; hip 23, ankle 27) ----------

def pushup_frame(arm: str):
    shoulder, elbow = Point(0.3, 0.5), Point(0.3, 0.7)
    wrist = Point(0.3, 0.9) if arm == "straight" else Point(0.45, 0.6)  # bent: about 56 degrees
    return body(p11=shoulder, p13=elbow, p15=wrist, p23=Point(0.55, 0.5), p27=Point(0.8, 0.5),
                p12=Point(0.3, 0.5, 0.1), p14=Point(0.3, 0.7, 0.1), p16=Point(0.3, 0.9, 0.1))


def test_pushup_counts_reps_and_checks_body_line():
    pushup = PushUpDetector()
    pushup.process(pushup_frame("straight"))
    pushup.process(pushup_frame("bent"))
    result = pushup.process(pushup_frame("straight"))
    assert result["reps"] == 1
    assert result["body_alignment"] == "Straight"
