from dataclasses import dataclass


@dataclass
class VehicleState:
    altitude_relative_m: float = 0.0
    climb_rate_m_s: float = 0.0
    time_s: float = 0.0
    connected: bool = False
    last_heartbeat_time: float = 0.0
