import nmap

def scan_target(target):
    """
    Scans the given target IP/domain for open ports and services.
    Returns a structured dictionary of results.
    """
    nm = nmap.PortScanner()
    print(f"Scanning {target} ... this may take a moment.")
    nm.scan(target, arguments="-sV")  # -sV = detect service/version info

    results = {}

    hosts_found = nm.all_hosts()
    if not hosts_found:
        return {"error": f"No response from {target}. It may be offline or blocking scans."}

    # python-nmap keys results by resolved IP, not the hostname you typed in
    host = hosts_found[0]

    for proto in nm[host].all_protocols():
        ports = nm[host][proto].keys()
        results[proto] = []
        for port in sorted(ports):
            service = nm[host][proto][port]
            results[proto].append({
                "port": port,
                "state": service.get("state"),
                "service": service.get("name"),
                "product": service.get("product"),
                "version": service.get("version"),
            })

    return results


if __name__ == "__main__":
    target = input("Enter IP or domain to scan: ")
    data = scan_target(target)
    print(data)