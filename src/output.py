import json
import csv
import sys
from typing import List
from datetime import datetime

try:
    from termcolor import colored
    HAS_TERMCOLOR = True
except ImportError:
    HAS_TERMCOLOR = False

from models import ScanResult, ScanStats

class ConsoleOutput:
    """Console output with optional colors."""
    
    def __init__(self, verbose: bool = False):
        self.verbose = verbose
    
    def _colorize(self, text: str, color: str) -> str:
        if HAS_TERMCOLOR:
            return colored(text, color)
        return text
    
    def print_result(self, result: ScanResult):
        """Print a single scan result."""
        status_color = 'green' if result.status == 'open' else 'red'
        status_str = self._colorize(result.status.upper(), status_color)
        
        if result.service:
            print(f"[{result.ip}:{result.port}] {status_str} ({result.service})")
        else:
            print(f"[{result.ip}:{result.port}] {status_str}")
    
    def print_stats(self, stats: ScanStats):
        """Print scan statistics."""
        print(f"\n[+] Scan complete: {stats.open_ports} open ports found")
        print(f"[+] Time: {stats.duration:.2f} seconds")
        print(f"[+] Scanned: {stats.total_hosts} hosts, {stats.total_ports} ports")
    
    def print_info(self, message: str):
        """Print info message."""
        print(f"[+] {message}")
    
    def print_error(self, message: str):
        """Print error message."""
        print(f"[-] {message}", file=sys.stderr)

class JSONOutput:
    """JSON output formatter."""
    
    def format_results(self, results: List[ScanResult]) -> str:
        """Format results as JSON."""
        data = []
        for r in results:
            data.append({
                'ip': r.ip,
                'port': r.port,
                'status': r.status,
                'service': r.service,
                'timestamp': r.timestamp.isoformat() if r.timestamp else None
            })
        return json.dumps(data, indent=2)

class CSVOutput:
    """CSV output formatter."""
    
    def format_results(self, results: List[ScanResult]) -> str:
        """Format results as CSV."""
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(['IP', 'Port', 'Status', 'Service', 'Timestamp'])
        
        for r in results:
            writer.writerow([
                r.ip,
                r.port,
                r.status,
                r.service or '',
                r.timestamp.isoformat() if r.timestamp else ''
            ])
        
        return output.getvalue()

def get_output_format(format_type: str, verbose: bool = False):
    """Get output handler by type."""
    if format_type == 'json':
        return JSONOutput()
    elif format_type == 'csv':
        return CSVOutput()
    else:
        return ConsoleOutput(verbose=verbose)