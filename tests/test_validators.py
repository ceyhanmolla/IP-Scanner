import pytest
import sys
sys.path.insert(0, 'IP-Scanner/src')

from validators import validate_ip, validate_port, parse_port_range, parse_ip_range

def test_validate_ip_valid():
    assert validate_ip("192.168.1.1") == True
    assert validate_ip("10.0.0.1") == True

def test_validate_ip_invalid():
    assert validate_ip("256.1.1.1") == False
    assert validate_ip("192.168.1") == False
    assert validate_ip("invalid") == False

def test_validate_port_valid():
    assert validate_port(80) == True
    assert validate_port(1) == True
    assert validate_port(65535) == True

def test_validate_port_invalid():
    assert validate_port(0) == False
    assert validate_port(65536) == False

def test_parse_port_range():
    assert parse_port_range("80") == [80]
    assert parse_port_range("1-5") == [1, 2, 3, 4, 5]
    assert parse_port_range("22,80,443") == [22, 80, 443]

def test_parse_ip_range_cidr():
    result = list(parse_ip_range("192.168.1.0/30"))
    assert len(result) == 4
    assert "192.168.1.0" in result
    assert "192.168.1.3" in result