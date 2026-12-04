from ipaddress import ip_network
answer = []
for prefix in range(33):
    network = ip_network(address + '/' + str(prefix), strict=False)
    if str(network.network_address) == required_network:
        answer.append(prefix)
print(*answer)
