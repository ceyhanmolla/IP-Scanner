import pytest
import asyncio
import sys
sys.path.insert(0, 'src')

from scanner import PortScanner

@pytest.mark.asyncio
async def test_scanner_initialization():
    scanner = PortScanner(
        targets=["192.168.1.1"],
        ports=[80],
        timeout=1.0,
        max_workers=10
    )
    
    assert scanner.targets == ["192.168.1.1"]
    assert scanner.ports == [80]
    assert scanner.timeout == 1.0

@pytest.mark.asyncio
async def test_scanner_single_port():
    scanner = PortScanner(
        targets=["127.0.0.1"],
        ports=[9999],  # Unlikely open port
        timeout=0.5,
        max_workers=10
    )
    
    results = await scanner.scan()
    
    # Should complete without error, result should be empty (port closed)
    assert isinstance(results, list)