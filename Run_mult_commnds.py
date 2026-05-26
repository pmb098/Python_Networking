import paramiko

commands = [
    "pwd",
    "whoami",
    "hostname",
    "uptime",
    "uname -a",
    "df -h",
    "free -m",
    "ls -la",
    "ifconfig",
    "netstat -tuln",
    "ps -aux",
    "history",
    "find . -type f -size +100M"
    ]

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

ssh.connect(hostname="hostname",
            username="username",
            password="password"
            )

for cmd in commands:
    print(f"\nRunning: {cmd}")
    stdin, stdout, stderr = ssh.exec_command(cmd)
    print(stdout.read().decode())
    
ssh.close()
