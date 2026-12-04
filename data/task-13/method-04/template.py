from ipaddress import ip_network
network = ip_network(address + '/' + str(prefix), strict=False)
count = network.num_addresses
usable = count - 2 if prefix <= 30 else count
print(usable)
