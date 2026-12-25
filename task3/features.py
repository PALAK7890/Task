from math import pi


def engineer(readings):
    watts = readings.torque * readings.rpm * (2 * pi / 60)
    return readings.assign(
        delta_k=readings.process - readings.air,
        watts=watts,
        wear_load=readings.wear * readings.torque,
        # The squared term lets logistic regression flag both power extremes.
        power_squared=(watts / 1000) ** 2,
    )
