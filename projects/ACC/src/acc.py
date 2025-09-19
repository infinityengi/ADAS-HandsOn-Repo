# ACC controller skeleton
class ACCController:
    def __init__(self, kp=1.0, ki=0.0, kd=0.0):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self._int = 0.0
        self._last_err = None

    def reset(self):
        self._int = 0.0
        self._last_err = None

    def update(self, speed_ref, speed_meas, dt):
        err = speed_ref - speed_meas
        self._int += err * dt
        der = 0.0 if self._last_err is None else (err - self._last_err) / dt
        self._last_err = err
        u = self.kp*err + self.ki*self._int + self.kd*der
        return u
