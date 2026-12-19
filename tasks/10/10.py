from ipaddress import ip_network

# Для другой задачи на сумму октетов меняй только IP-адрес и маску.
ip = "192.168.159.86"
mask = "255.255.252.0"

# strict=False позволяет указать адрес узла и найти его сеть.
net = ip_network(ip + "/" + mask, strict=False)
a = net.network_address  # адрес сети
print(sum(a.packed))  # складываем четыре октета

# Если нужен сам адрес сети, замени последнюю команду на print(a).
