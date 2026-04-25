import asyncio
import socket
from typing import List, Optional
from datetime import datetime

from models import ScanResult, ScanStats, HostResult
from validators import validate_ip, validate_port

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "MSRPC",
    137: "NETBIOS-NS",
    138: "NETBIOS-DGM",
    139: "NETBIOS-SSN",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    993: "IMAPS",
    995: "POP3S",
    1433: "MSSQL",
    1521: "ORACLE",
    3306: "MYSQL",
    3389: "RDP",
    5432: "POSTGRESQL",
    5900: "VNC",
    6379: "REDIS",
    8080: "HTTP-PROXY",
    8443: "HTTPS-ALT",
    27017: "MONGODB"
}

class PortScanner:
    """Async port scanner using asyncio."""
    
    def __init__(
        self,
        targets: List[str],
        ports: List[int],
        timeout: float = 1.0,
        max_workers: int = 100
    ):
        self.targets = targets
        self.ports = ports
        self.timeout = timeout
        self.max_workers = max_workers
        self.results: List[ScanResult] = []
        self._running = False
    
    async def _scan_port(self, ip: str, port: int) -> Optional[ScanResult]:
        """Scan a single port on a single host."""
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setblocking(False)
        
        try:
            loop = asyncio.get_event_loop()
            await asyncio.wait_for(
                loop.sock_connect(sock, (ip, port)),
                timeout=self.timeout
            )
            
            service = COMMON_PORTS.get(port)
            return ScanResult(
                ip=ip,
                port=port,
                status="open",
                service=service
            )
        except asyncio.TimeoutError:
            return ScanResult(ip=ip, port=port, status="filtered")
        except ConnectionRefusedError:
            return ScanResult(ip=ip, port=port, status="closed")
        except Exception:
            return None
        finally:
            sock.close()
    
    async def _worker(self, queue: asyncio.Queue):
        """Worker that processes tasks from queue."""
        while self._running:
            try:
                ip, port = await asyncio.wait_for(queue.get(), timeout=0.5)
                result = await self._scan_port(ip, port)
                
                if result and result.status == "open":
                    self.results.append(result)
                
                queue.task_done()
            except asyncio.TimeoutError:
                continue
            except Exception:
                continue
    
    async def scan(self) -> List[ScanResult]:
        """Run the port scan."""
        self._running = True
        self.results = []
        
        queue = asyncio.Queue()
        
        for ip in self.targets:
            for port in self.ports:
                await queue.put((ip, port))
        
        total_tasks = len(self.targets) * len(self.ports)
        
        workers = [
            asyncio.create_task(self._worker(queue))
            for _ in range(min(self.max_workers, total_tasks))
        ]
        
        await queue.join()
        
        self._running = False
        for w in workers:
            w.cancel()
        
        await asyncio.gather(*workers, return_exceptions=True)
        
        return self.results
    
    def get_stats(self, start_time: datetime, end_time: datetime) -> ScanStats:
        """Get scan statistics."""
        return ScanStats(
            total_hosts=len(self.targets),
            total_ports=len(self.targets) * len(self.ports),
            open_ports=len(self.results),
            start_time=start_time,
            end_time=end_time
        )

async def run_scan(
    targets: List[str],
    ports: List[int],
    timeout: float = 1.0,
    max_workers: int = 100,
    callback=None
) -> List[ScanResult]:
    """Convenience function to run a scan."""
    scanner = PortScanner(targets, ports, timeout, max_workers)
    
    if callback:
        callback(f"Starting scan: {len(targets)} hosts, {len(ports)} ports")
    
    return await scanner.scan()