import ipaddress
from typing import List, Iterator

def validate_ip(ip_str: str) -> bool:
    """Validate IP address format."""
    try:
        ipaddress.ip_address(ip_str)
        return True
    except ValueError:
        return False

def validate_port(port: int) -> bool:
    """Validate port number."""
    return 1 <= port <= 65535

def parse_port_range(port_str: str) -> List[int]:
    """Parse port string like '80', '1-1000', '22,80,443'."""
    ports = []
    port_str = port_str.strip()
    
    if ',' in port_str:
        for part in port_str.split(','):
            ports.extend(parse_port_range(part))
        return sorted(set(ports))
    
    if '-' in port_str:
        start, end = port_str.split('-')
        start = int(start.strip())
        end = int(end.strip())
        return list(range(start, end + 1))
    
    return [int(port_str)]

def parse_ip_range(ip_str: str) -> Iterator[str]:
    """Parse IP string like '192.168.1.1', '192.168.1.0/24', '192.168.1.1-10'."""
    ip_str = ip_str.strip()
    
    if '/' in ip_str:
        network = ipaddress.ip_network(ip_str, strict=False)
        for ip in network:
            yield str(ip)
    elif '-' in ip_str:
        base, end = ip_str.rsplit('-', 1)
        base_ip = ipaddress.ip_address(base.strip())
        start_last_octet = int(str(base_ip).split('.')[-1])
        end_octet = int(end.strip())
        
        for i in range(start_last_octet, end_octet + 1):
            parts = str(base_ip).split('.')
            parts[-1] = str(i)
            yield '.'.join(parts)
    else:
        yield ip_str