import paramiko

#Download File from Server

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect(hostname="hostname",
            username ="username",
            password ="pass"
            )

sftp = ssh.open_sftp()

sftp.get("C:\Users\Pavitra\OneDrive\Desktop\digitalxc\python_networking","C:\Users\Pavitra\OneDrive\Desktop\digitalxc")

print("files downloded")

sftp.close()
ssh.close()
