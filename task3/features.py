from math import pi


def engineer(frame):
    return frame.assign(
        delta_k=frame.process - frame.air,
        watts=frame.torque * frame.rpm * (2 * pi / 60),
        wear_load=frame.wear * frame.torque,
    )
