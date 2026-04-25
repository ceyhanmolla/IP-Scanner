from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime

@dataclass
class ScanResult:
    ip: str
    port: int
    status: str  # "open", "closed", "filtered"
    service: Optional[str] = None
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

@dataclass
class ScanStats:
    total_hosts: int
    total_ports: int
    open_ports: int
    start_time: datetime
    end_time: Optional[datetime] = None
    
    @property
    def duration(self) -> float:
        if self.end_time:
            return (self.end_time - self.start_time).total_seconds()
        return 0.0

@dataclass
class HostResult:
    ip: str
    open_ports: List[ScanResult]