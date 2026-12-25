from math import pi


def engineer(frame):
    """Convert rpm to radians per second for shaft power and keep the raw readings."""
    return frame.assign(
        delta_k=frame.process - frame.air,
        watts=frame.torque * frame.rpm * (2 * pi / 60),
        wear_load=frame.wear * frame.torque,
    )


def power_extremes(frame):
    # A linear score needs curvature to flag both low and high power.
    return frame.assign(power_squared=(frame.watts / 1000) ** 2)
