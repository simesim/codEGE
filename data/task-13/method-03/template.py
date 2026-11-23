from ipaddress import ip_network
for prefix in range(32, -1, -1):
    net = ip_network(f'{host}/{prefix}', strict=False)
    if str(net.network_address) == network:
        print(prefix)
        break
