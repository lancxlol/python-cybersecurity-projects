"""Review common TCP ports on a network you own or have permission to assess.

Requires the Nmap program and the python-nmap package.
"""
import argparse
import ipaddress
import nmap

PORT_NOTES = {
    21: "FTP may send credentials or data without encryption",
    23: "Telnet is unencrypted",
    80: "HTTP is unencrypted; check whether HTTPS is available",
    554: "RTSP service; review authentication and exposure",
    1883: "MQTT; check whether transport security and authentication are enabled",
}
PORTS = ",".join(str(port) for port in PORT_NOTES)

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("network", help="Authorised IP or CIDR range, e.g. 192.0.2.10")
    args = parser.parse_args()

    try:
        ipaddress.ip_network(args.network, strict=False)
    except ValueError:
        parser.error("Enter a valid IP address or CIDR network.")

    print("Only continue if you own this network or have explicit permission.")
    if input(f"Confirm authorised scan of {args.network} (type YES): ").strip() != "YES":
        print("Cancelled.")
        return

    scanner = nmap.PortScanner()
    try:
        scanner.scan(hosts=args.network, arguments=f"-sT -p {PORTS} --host-timeout 20s")
    except nmap.PortScannerError as error:
        print(f"Nmap error: {error}")
        return
    except OSError as error:
        print(f"Could not start Nmap. Is Nmap installed? {error}")
        return

    hosts = scanner.all_hosts()
    if not hosts:
        print("No responding hosts were found in this scan.")
        return

    for host in hosts:
        print(f"\nHost: {host} ({scanner[host].state()})")
        for port in PORT_NOTES:
            state = scanner[host].get("tcp", {}).get(port, {}).get("state", "not reported")
            if state == "open":
                print(f"  TCP {port}: OPEN — {PORT_NOTES[port]}")
            else:
                print(f"  TCP {port}: {state}")
    print("\nAn open port is not automatically a vulnerability or evidence of compromise.")

if __name__ == "__main__":
    main()
