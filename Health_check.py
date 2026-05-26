import paramiko

servers = [
    {
        "host": "192.168.1.10",
        "username": "ubuntu",
        "password": "admin123"
    },
    {
        "host": "192.168.1.11",
        "username": "ubuntu",
        "password": "admin123"
    }
]

commands = {
    "CPU": "top -bn1 | grep Cpu",
    "Memory": "free -m",
    "Disk": "df -h"
}

for server in servers:

    print(f"\nConnecting to {server['host']}")

    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    ssh.connect(
        hostname=server["host"],
        username=server["username"],
        password=server["password"]
    )

    for name, cmd in commands.items():

        print(f"\n{name} Usage")

        stdin, stdout, stderr = ssh.exec_command(cmd)

        output = stdout.read().decode()

        print(output)

    ssh.close()