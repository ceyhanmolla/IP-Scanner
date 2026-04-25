#!/usr/bin/env python3
"""IP-Scanner - Modern Async Port Scanner"""

import asyncio
import sys
import signal
from datetime import datetime
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from parsers import parse_args
from validators import parse_ip_range, parse_port_range
from scanner import PortScanner
from output import get_output_format, ConsoleOutput

class ScanManager:
    """Manage scan execution with graceful shutdown."""
    
    def __init__(self):
        self.scanner = None
        self.console = ConsoleOutput(verbose=True)
        self.interrupted = False
    
    def signal_handler(self, signum, frame):
        """Handle Ctrl+C gracefully."""
        self.console.print_error("\nInterrupted by user. Saving results...")
        self.interrupted = True
        if self.scanner:
            self.scanner._running = False

def main():
    """Main entry point."""
    args = parse_args()
    
    manager = ScanManager()
    signal.signal(signal.SIGINT, manager.signal_handler)
    
    # Parse targets and ports
    try:
        targets = list(parse_ip_range(args.target))
        ports = parse_port_range(args.ports)
    except Exception as e:
        print(f"Error parsing input: {e}", file=sys.stderr)
        sys.exit(1)
    
    console = ConsoleOutput(verbose=args.verbose)
    
    # Print scan info
    console.print_info(f"Starting scan on {args.target}")
    console.print_info(f"Scanning {len(targets)} hosts, ports {args.ports}")
    console.print_info(f"Workers: {args.workers}, Timeout: {args.timeout}s\n")
    
    # Create scanner
    scanner = PortScanner(
        targets=targets,
        ports=ports,
        timeout=args.timeout,
        max_workers=args.workers
    )
    manager.scanner = scanner
    
    # Run scan
    start_time = datetime.now()
    
    try:
        results = asyncio.run(scanner.scan())
    except KeyboardInterrupt:
        console.print_error("Scan interrupted")
        results = scanner.results
    
    end_time = datetime.now()
    
    # Print results
    if args.verbose:
        for result in results:
            console.print_result(result)
    
    # Print stats
    stats = scanner.get_stats(start_time, end_time)
    console.print_stats(stats)
    
    # Save to file if specified
    if args.output:
        output_handler = get_output_format(args.format)
        try:
            with open(args.output, 'w') as f:
                f.write(output_handler.format_results(results))
            console.print_info(f"Results saved to {args.output}")
        except Exception as e:
            console.print_error(f"Failed to save results: {e}")
    
    return 0 if not manager.interrupted else 1

if __name__ == "__main__":
    sys.exit(main())