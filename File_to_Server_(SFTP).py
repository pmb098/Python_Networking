import paramiko

#Upload File to Server (SFTP)

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

ssh.connect(hostname="hostname",
            username="username",
            password="pass"
            )

#crete sftp

sftp = ssh.open_sftp()
sftp.put("C:\Users\Pavitra\OneDrive\Desktop\digitalxc","C:\Users\Pavitra\OneDrive\Desktop\digitalxc\python_networking")

print("file uploded succussfully")

sftp.close()
ssh.close()