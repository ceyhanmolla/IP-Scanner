# IP-Scanner

Modern, high-performance async port scanner built with Python asyncio.

## Features

- ⚡ High-speed scanning with asyncio
- 🎯 Support for single IP, CIDR notation, and IP ranges
- 🔧 Flexible port specification (single, range, or list)
- 📊 Multiple output formats (Console, JSON, CSV)
- 🎨 Colorful terminal output
- ⌨️ Graceful shutdown (Ctrl+C)

## Installation

```bash
git clone https://github.com/yourusername/IP-Scanner.git
cd IP-Scanner
```

No external dependencies required! Uses only Python standard library.

## Usage

### Basic Scan

```bash
python main.py 192.168.1.1
```

### Scan Specific Ports

```bash
# Single port
python main.py 192.168.1.1 -p 80

# Port range
python main.py 192.168.1.1 -p 1-1000

# Port list
python main.py 192.168.1.1 -p 22,80,443
```

### Scan Network

```bash
# CIDR notation
python main.py 192.168.1.0/24 -p 22,80,443

# IP range
python main.py 192.168.1.1-10 -p 1-1000
```

### Advanced Options

```bash
# Custom workers and timeout
python main.py 192.168.1.0/24 -p 1-1000 -w 200 -t 2.0

# Save results to JSON
python main.py 192.168.1.0/24 -p 80,443 -o results.json -f json

# Save results to CSV
python main.py 192.168.1.0/24 -p 80,443 -o results.csv -f csv
```

## Options

| Option | Description | Default |
|--------|-------------|---------|
| `target` | IP address or network | Required |
| `-p, --ports` | Port(s) to scan | 1-1000 |
| `-t, --timeout` | Connection timeout (seconds) | 1.0 |
| `-w, --workers` | Concurrent workers | 100 |
| `-o, --output` | Output file | None |
| `-f, --format` | Output format (json/csv) | json |
| `-v, --verbose` | Verbose output | False |

## Examples

### Scan local network for web servers

```bash
python main.py 192.168.1.0/24 -p 80,443,8080 -w 50
```

### Quick port check

```bash
python main.py 10.0.0.1 -p 22 -t 0.5
```

### Full port scan with results

```bash
python main.py 192.168.1.1 -p 1-65535 -o scan_results.json -v
```

## License

MIT License