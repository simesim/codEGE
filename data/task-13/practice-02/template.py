from ipaddress import ip_network
network = ip_network(address + '/' + str(prefix), strict=False)
print(network.network_address, network.broadcast_address)
