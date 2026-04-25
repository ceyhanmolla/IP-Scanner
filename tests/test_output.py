import sys
sys.path.insert(0, '/Users/ceyhanmolla/Desktop/SAAS/IP-Scanner/src')

import pytest
import json
import csv
import io

from output import ConsoleOutput, JSONOutput, CSVOutput
from models import ScanResult
from datetime import datetime

def test_console_output(capsys):
    output = ConsoleOutput(verbose=True)
    result = ScanResult(ip="192.168.1.1", port=22, status="open", service="SSH")
    output.print_result(result)
    
    captured = capsys.readouterr()
    assert "192.168.1.1" in captured.out
    assert "22" in captured.out
    assert "OPEN" in captured.out

def test_json_output():
    output = JSONOutput()
    results = [
        ScanResult(ip="192.168.1.1", port=22, status="open", service="SSH"),
        ScanResult(ip="192.168.1.1", port=80, status="open", service="HTTP")
    ]
    
    json_str = output.format_results(results)
    data = json.loads(json_str)
    
    assert len(data) == 2
    assert data[0]["ip"] == "192.168.1.1"
    assert data[0]["port"] == 22