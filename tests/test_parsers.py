import pytest
import sys
sys.path.insert(0, 'IP-Scanner/src')

from parsers import create_parser, parse_args

def test_parser_default_values():
    parser = create_parser()
    args = parser.parse_args(['192.168.1.1'])
    
    assert args.target == '192.168.1.1'
    assert args.ports == '1-1000'
    assert args.timeout == 1.0
    assert args.workers == 100

def test_parser_all_args():
    parser = create_parser()
    args = parser.parse_args([
        '192.168.1.0/24',
        '-p', '22,80,443',
        '-t', '2.5',
        '-w', '50',
        '-o', 'results.json',
        '-f', 'json'
    ])
    
    assert args.target == '192.168.1.0/24'
    assert args.ports == '22,80,443'
    assert args.timeout == 2.5
    assert args.workers == 50
    assert args.output == 'results.json'
    assert args.format == 'json'