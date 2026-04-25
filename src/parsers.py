import argparse

def create_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser."""
    parser = argparse.ArgumentParser(
        description='IP-Scanner - Modern Async Port Scanner',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s 192.168.1.1 -p 80
  %(prog)s 192.168.1.0/24 -p 1-1000 -w 100
  %(prog)s 10.0.0.1 -p 22,80,443 -o results.json -f json
        '''
    )
    
    parser.add_argument(
        'target',
        help='IP address or network (e.g., 192.168.1.1, 192.168.1.0/24)'
    )
    
    parser.add_argument(
        '-p', '--ports',
        default='1-1000',
        help='Port(s) to scan: single (80), range (1-1000), or list (22,80,443). Default: 1-1000'
    )
    
    parser.add_argument(
        '-t', '--timeout',
        type=float,
        default=1.0,
        help='Connection timeout in seconds. Default: 1.0'
    )
    
    parser.add_argument(
        '-w', '--workers',
        type=int,
        default=100,
        help='Number of concurrent workers. Default: 100'
    )
    
    parser.add_argument(
        '-o', '--output',
        help='Output file path (optional)'
    )
    
    parser.add_argument(
        '-f', '--format',
        choices=['json', 'csv'],
        default='json',
        help='Output format. Default: json'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    
    return parser

def parse_args(args=None):
    """Parse command line arguments."""
    parser = create_parser()
    return parser.parse_args(args)