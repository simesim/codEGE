from ipaddress import ip_network
network = ip_network(address, strict=False)
print(network.network_address, network.broadcast_address, network.num_addresses)
