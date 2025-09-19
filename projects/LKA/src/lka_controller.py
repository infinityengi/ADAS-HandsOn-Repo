# LKA controller skeleton (PD controller)
class LKAController:
    def __init__(self, kp=0.5, kd=0.1):
        self.kp = kp
        self.kd = kd
        self._last_err = None

    def reset(self):
        self._last_err = None

    def update(self, cross_track_error, dt):
        der = 0.0 if self._last_err is None else (cross_track_error - self._last_err) / dt
        self._last_err = cross_track_error
        return self.kp * cross_track_error + self.kd * der
