# Python Port Scanner

A simple TCP port scanner written in Python using the standard library.

## Features

- Accepts an IP address or hostname.
- Scans a user-selected port range.
- Identifies open TCP ports.
- Attempts to display the associated service name.
- Uses a configurable socket timeout (currently 0.5 seconds).

## Requirements

- Python 3.8 or newer
- No third-party packages required

## Run

```bash
python port_scanner.py
```

When prompted, enter:
1. The target IP address or hostname.
2. The first port to scan.
3. The last port to scan.

Example:

```text
Enter target IP or hostname: 127.0.0.1
Start port: 1
End port: 1024
```

## How it works

The script resolves the target hostname to an IPv4 address, then attempts a TCP connection to each port in the selected range. Ports that accept a connection are reported as open.

## Responsible use

Use this tool only on systems you own or have explicit permission to test. Port scanning systems without authorization may violate laws, policies, or terms of service. Keep scans limited to an approved target and port range.

## Limitations

- Scans TCP ports only.
- Uses sequential connections, so large ranges may take time.
- Does not perform service version detection or vulnerability testing.
- Service names are based on the local system's service database and may not identify the actual application running on a port.

## License

No license has been specified yet. Unless a license is added, the source code remains subject to the applicable default copyright rules.
