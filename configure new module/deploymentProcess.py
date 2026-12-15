
C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@24.204.87.61
ssh: connect to host 24.204.87.61 port 22: Connection timed out

C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Fri Oct 30 04:44:01 UTC 2026

  System load:  0.32              Temperature:           -273.1 C
  Usage of /:   42.6% of 6.61GB   Processes:             119
  Memory usage: 30%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Wed Oct 28 05:13:46 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ client_loop: send disconnect: Connection reset

C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Fri Oct 30 05:27:41 UTC 2026

  System load:  0.0               Temperature:           -273.1 C
  Usage of /:   42.6% of 6.61GB   Processes:             121
  Memory usage: 30%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Fri Oct 30 04:44:02 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ cat /etc/os-release
PRETTY_NAME="Ubuntu 26.04.1 LTS"
NAME="Ubuntu"
VERSION_ID="26.04"
VERSION="26.04.1 LTS (Resolute Raccoon)"
VERSION_CODENAME=resolute
ID=ubuntu
ID_LIKE=debian
HOME_URL="https://www.ubuntu.com/"
SUPPORT_URL="https://help.ubuntu.com/"
BUG_REPORT_URL="https://bugs.launchpad.net/ubuntu/"
PRIVACY_POLICY_URL="https://www.ubuntu.com/legal/terms-and-policies/privacy-policy"
UBUNTU_CODENAME=resolute
LOGO=ubuntu-logo
ubuntu@ip-172-31-12-247:~$ uname -m
x86_64
ubuntu@ip-172-31-12-247:~$ free -h
               total        used        free      shared  buff/cache   available
Mem:           908Mi       337Mi       124Mi       2.7Mi       569Mi       570Mi
Swap:             0B          0B          0B
ubuntu@ip-172-31-12-247:~$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       6.7G  2.9G  3.8G  43% /
ubuntu@ip-172-31-12-247:~$ node -v
Command 'node' not found, but can be installed with:
sudo apt install nodejs
ubuntu@ip-172-31-12-247:~$ npm -v
Command 'npm' not found, but can be installed with:
sudo apt install npm
ubuntu@ip-172-31-12-247:~$ sudo systemctl status mosquitto --no-pager
● mosquitto.service - Mosquitto MQTT Broker
     Loaded: loaded (/usr/lib/systemd/system/mosquitto.service; enabled; preset: enabled)
     Active: active (running) since Mon 2026-10-26 07:29:19 UTC; 3 days ago
 Invocation: 4413a4dcf1e8461fa2097ac13f1ebb96
       Docs: man:mosquitto.conf(5)
             man:mosquitto(8)
    Process: 103627 ExecReload=/bin/kill -HUP $MAINPID (code=exited, status=0/SUCCESS)
   Main PID: 89110 (mosquitto)
      Tasks: 1 (limit: 627)
     Memory: 3.6M (peak: 9.6M)
        CPU: 2min 25.181s
     CGroup: /system.slice/mosquitto.service
             └─89110 /usr/sbin/mosquitto -c /etc/mosquitto/mosquitto.conf

Oct 26 07:29:19 ip-172-31-12-247 mosquitto[89110]: 1792999759: Loading config file /etc/mosquitto/conf.d/tls.conf
Oct 26 07:29:19 ip-172-31-12-247 systemd[1]: Started mosquitto.service - Mosquitto MQTT Broker.
Oct 27 00:01:13 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 27 00:01:13 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
Oct 28 00:18:37 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 28 00:18:37 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
Oct 29 00:45:37 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 29 00:45:37 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
Oct 30 00:58:13 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 30 00:58:13 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
ubuntu@ip-172-31-12-247:~$ sudo ss -ltnp
State       Recv-Q      Send-Q           Local Address:Port           Peer Address:Port      Process
LISTEN      0           4096             127.0.0.53%lo:53                  0.0.0.0:*          users:(("systemd-resolve",pid=81998,fd=18))
LISTEN      0           100                    0.0.0.0:1883                0.0.0.0:*          users:(("mosquitto",pid=89110,fd=5))
LISTEN      0           4096                127.0.0.54:53                  0.0.0.0:*          users:(("systemd-resolve",pid=81998,fd=20))
LISTEN      0           100                    0.0.0.0:8883                0.0.0.0:*          users:(("mosquitto",pid=89110,fd=6))
LISTEN      0           4096                   0.0.0.0:22                  0.0.0.0:*          users:(("sshd",pid=82001,fd=3),("systemd",pid=1,fd=131))
LISTEN      0           4096                      [::]:22                     [::]:*          users:(("sshd",pid=82001,fd=4),("systemd",pid=1,fd=132))
ubuntu@ip-172-31-12-247:~$ client_loop: send disconnect: Connection reset

C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Fri Oct 30 05:43:14 UTC 2026

  System load:  0.0               Temperature:           -273.1 C
  Usage of /:   42.6% of 6.61GB   Processes:             124
  Memory usage: 30%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Fri Oct 30 05:27:42 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ TOKEN=$(curl -fsS -X PUT \
  "http://169.254.169.254/latest/api/token" \
  -H "X-aws-ec2-metadata-token-ttl-seconds: 60")

curl -fsS \
  -H "X-aws-ec2-metadata-token: $TOKEN" \
  http://169.254.169.254/latest/meta-data/instance-type
t3.microubuntu@ip-172-31-12TOKEN=$(curl -fsS -X PUT \-X PUT \
  "http://169.254.169.254/latest/api/token" \
  -H "X-aws-ec2-metadata-token-ttl-seconds: 60")
ubuntu@ip-172-31-12-247:~$ TOKEN=$(curl -fsS -X PUT \
  "http://169.254.169.254/latest/api/token" \
  -H "X-aws-ec2-metadata-token-ttl-seconds: 60")
ubuntu@ip-172-31-12-247:~$ echo "===== PostgreSQL version ====="
psql --version || true

echo "===== Installed PostgreSQL packages ====="
dpkg -l | grep postgresql || true

echo "===== PostgreSQL service ====="
sudo systemctl status postgresql --no-pager || true

echo "===== PostgreSQL clusters ====="
sudo pg_lsclusters || true
===== PostgreSQL version =====
Command 'psql' not found, but can be installed with:
sudo apt install postgresql-client-common
===== Installed PostgreSQL packages =====
===== PostgreSQL service =====
Unit postgresql.service could not be found.
===== PostgreSQL clusters =====
sudo: 'pg_lsclusters': command not found
ubuntu@ip-172-31-12-247:~$ sudo grep -RniE \
'^[[:space:]]*(listener|allow_anonymous|password_file|acl_file|cafile|certfile|keyfile|per_listener_settings)' \
/etc/mosquitto/
/etc/mosquitto/conf.d/mqtt.conf:1:listener 1883 0.0.0.0
/etc/mosquitto/conf.d/mqtt.conf:2:allow_anonymous true
/etc/mosquitto/conf.d/tls.conf:1:listener 8883 0.0.0.0
/etc/mosquitto/conf.d/tls.conf:4:cafile /etc/mosquitto/certs/server.crt
/etc/mosquitto/conf.d/tls.conf:5:certfile /etc/mosquitto/certs/server.crt
/etc/mosquitto/conf.d/tls.conf:6:keyfile /etc/mosquitto/certs/server.key
/etc/mosquitto/conf.d/tls.conf:10:allow_anonymous false
/etc/mosquitto/conf.d/tls.conf:11:password_file /etc/mosquitto/passwd
/etc/mosquitto/conf.d/tls.conf:12:acl_file /etc/mosquitto/acl
/etc/mosquitto/mosquitto.conf:14:per_listener_settings true
ubuntu@ip-172-31-12-247:~$ lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTSclient_loop: send disconnect: Connection reset

C:\Users\knikk\Downloads\aws>
C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Fri Oct 30 05:50:14 UTC 2026

  System load:  0.0               Temperature:           -273.1 C
  Usage of /:   42.6% of 6.61GB   Processes:             128
  Memory usage: 31%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Fri Oct 30 05:43:14 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
NAME          SIZE FSTYPE   MOUNTPOINTS
loop0        28.4M squashfs /snap/amazon-ssm-agent/13349
loop1        28.2M squashfs /snap/amazon-ssm-agent/13009
loop2          74M squashfs /snap/core22/2411
loop3          74M squashfs /snap/core22/2955
loop4        49.3M squashfs /snap/snapd/26865
loop5        44.7M squashfs /snap/snapd/28254
nvme0n1         8G
├─nvme0n1p1   6.9G ext4     /
├─nvme0n1p13 1023M ext4     /boot
├─nvme0n1p14    4M
└─nvme0n1p15  106M vfat     /boot/efi
ubuntu@ip-172-31-12-247:~$ client_loop: send disconnect: Connection reset

C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Fri Oct 30 08:49:18 UTC 2026

  System load:  0.08              Temperature:           -273.1 C
  Usage of /:   42.6% of 6.61GB   Processes:             119
  Memory usage: 30%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Fri Oct 30 05:50:14 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ echo "========== MAIN CONFIG =========="
sudo cat /etc/mosquitto/mosquitto.conf

echo "========== MQTT CONFIG =========="
sudo cat /etc/mosquitto/conf.d/mqtt.conf

echo "========== TLS CONFIG =========="
sudo cat /etc/mosquitto/conf.d/tls.conf

echo "========== ACL =========="
sudo cat /etc/mosquitto/acl

echo "========== MQTT USERS =========="
sudo cut -d: -f1 /etc/mosquitto/passwd

echo "========== DISK =========="
lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS

echo "========== MQTT LISTENERS =========="
sudo ss -ltnp | grep -E ':(1883|8883)\b'
========== MAIN CONFIG ==========
# Place your local configuration in /etc/mosquitto/conf.d/
#
# A full description of the configuration file is at
# /usr/share/doc/mosquitto/examples/mosquitto.conf

#pid_file /run/mosquitto/mosquitto.pid

persistence true
persistence_location /var/lib/mosquitto/

log_dest file /var/log/mosquitto/mosquitto.log
log_type all

per_listener_settings true
include_dir /etc/mosquitto/conf.d
========== MQTT CONFIG ==========
listener 1883 0.0.0.0
allow_anonymous true
========== TLS CONFIG ==========
listener 8883 0.0.0.0
protocol mqtt

cafile /etc/mosquitto/certs/server.crt
certfile /etc/mosquitto/certs/server.crt
keyfile /etc/mosquitto/certs/server.key

require_certificate false

allow_anonymous false
password_file /etc/mosquitto/passwd
acl_file /etc/mosquitto/acl
========== ACL ==========
# Device-specific permissions.
# %c is replaced by the connecting MQTT client's ID.

pattern write tb/%c/telemetry
pattern write tb/%c/status

pattern read  tb/%c/led/command
pattern write tb/%c/led/ack

pattern read  tb/%c/config/command
pattern write tb/%c/config/ack
pattern write tb/%c/config/status

pattern write tb/%c/availability


# Backend permissions.
user tb_backend

topic read  tb/+/telemetry
topic read  tb/+/status
topic read  tb/+/ack
topic read  tb/+/availability

topic write tb/+/command
topic write tb/+/led/command
topic read  tb/+/led/ack

topic write tb/+/config/command
topic read  tb/+/config/ack
topic read  tb/+/config/status
========== MQTT USERS ==========
pico001
tb_backend
========== DISK ==========
NAME          SIZE FSTYPE   MOUNTPOINTS
loop0        28.4M squashfs /snap/amazon-ssm-agent/13349
loop1        28.2M squashfs /snap/amazon-ssm-agent/13009
loop2          74M squashfs /snap/core22/2411
loop3          74M squashfs /snap/core22/2955
loop4        49.3M squashfs /snap/snapd/26865
loop5        44.7M squashfs /snap/snapd/28254
nvme0n1         8G
├─nvme0n1p1   6.9G ext4     /
├─nvme0n1p13 1023M ext4     /boot
├─nvme0n1p14    4M
└─nvme0n1p15  106M vfat     /boot/efi
========== MQTT LISTENERS ==========
LISTEN 0      100          0.0.0.0:1883      0.0.0.0:*    users:(("mosquitto",pid=89110,fd=5))
LISTEN 0      100          0.0.0.0:8883      0.0.0.0:*    users:(("mosquitto",pid=89110,fd=6))
ubuntu@ip-172-31-12-247:~$ client_loop: send disconnect: Connection reset

C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Fri Oct 30 09:17:19 UTC 2026

  System load:  0.0               Temperature:           -273.1 C
  Usage of /:   42.6% of 6.61GB   Processes:             123
  Memory usage: 31%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Fri Oct 30 08:49:19 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ sudo systemctl status mosquitto --no-pager
● mosquitto.service - Mosquitto MQTT Broker
     Loaded: loaded (/usr/lib/systemd/system/mosquitto.service; enabled; preset: enabled)
     Active: active (running) since Mon 2026-10-26 07:29:19 UTC; 4 days ago
 Invocation: 4413a4dcf1e8461fa2097ac13f1ebb96
       Docs: man:mosquitto.conf(5)
             man:mosquitto(8)
    Process: 103627 ExecReload=/bin/kill -HUP $MAINPID (code=exited, status=0/SUCCESS)
   Main PID: 89110 (mosquitto)
      Tasks: 1 (limit: 627)
     Memory: 3.4M (peak: 9.6M)
        CPU: 2min 30.952s
     CGroup: /system.slice/mosquitto.service
             └─89110 /usr/sbin/mosquitto -c /etc/mosquitto/mosquitto.conf

Oct 26 07:29:19 ip-172-31-12-247 mosquitto[89110]: 1792999759: Loading config file /etc/mosquitto/conf.d/tls.conf
Oct 26 07:29:19 ip-172-31-12-247 systemd[1]: Started mosquitto.service - Mosquitto MQTT Broker.
Oct 27 00:01:13 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 27 00:01:13 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
Oct 28 00:18:37 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 28 00:18:37 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
Oct 29 00:45:37 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 29 00:45:37 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
Oct 30 00:58:13 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 30 00:58:13 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
ubuntu@ip-172-31-12-247:~$ client_loop: send disconnect: Connection reset

C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Fri Oct 30 10:22:04 UTC 2026

  System load:  0.0               Temperature:           -273.1 C
  Usage of /:   42.6% of 6.61GB   Processes:             126
  Memory usage: 31%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Fri Oct 30 09:17:20 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ sudo cp /etc/mosquitto/conf.d/mqtt.conf \
/etc/mosquitto/conf.d/mqtt.conf.backup
ubuntu@ip-172-31-12-247:~$ sudo tee /etc/mosquitto/conf.d/mqtt.conf > /dev/null <<'EOF'
listener 1883 127.0.0.1

allow_anonymous false
password_file /etc/mosquitto/passwd
acl_file /etc/mosquitto/acl
EOF
ubuntu@ip-172-31-12-247:~$ sudo systemctl restart mosquitto
ubuntu@ip-172-31-12-247:~$ sudo systemctl status mosquitto --no-pager
● mosquitto.service - Mosquitto MQTT Broker
     Loaded: loaded (/usr/lib/systemd/system/mosquitto.service; enabled; preset: enabled)
     Active: active (running) since Fri 2026-10-30 10:24:42 UTC; 6s ago
 Invocation: 457d54c3802040c0bc06da37918937c4
       Docs: man:mosquitto.conf(5)
             man:mosquitto(8)
   Main PID: 105962 (mosquitto)
      Tasks: 1 (limit: 627)
     Memory: 1.8M (peak: 2.1M)
        CPU: 20ms
     CGroup: /system.slice/mosquitto.service
             └─105962 /usr/sbin/mosquitto -c /etc/mosquitto/mosquitto.conf

Oct 30 10:24:42 ip-172-31-12-247 systemd[1]: Starting mosquitto.service - Mosquitto MQTT Broker...
Oct 30 10:24:42 ip-172-31-12-247 mosquitto[105962]: 1793355882: Loading config file /etc/mosquitto/conf.d/mqtt.conf
Oct 30 10:24:42 ip-172-31-12-247 mosquitto[105962]: 1793355882: Loading config file /etc/mosquitto/conf.d/tls.conf
Oct 30 10:24:42 ip-172-31-12-247 systemd[1]: Started mosquitto.service - Mosquitto MQTT Broker.
ubuntu@ip-172-31-12-247:~$ sudo ss -ltnp | grep -E ':(1883|8883)\b'
LISTEN 0      100        127.0.0.1:1883      0.0.0.0:*    users:(("mosquitto",pid=105962,fd=5))
LISTEN 0      100          0.0.0.0:8883      0.0.0.0:*    users:(("mosquitto",pid=105962,fd=6))
ubuntu@ip-172-31-12-247:~$ sudo journalctl -u mosquitto -n 30 --no-pager
Oct 24 09:43:41 ip-172-31-12-247 systemd[1]: Started mosquitto.service - Mosquitto MQTT Broker.
Oct 24 09:58:24 ip-172-31-12-247 mosquitto[83383]: warning: can't get client address: Connection reset by peer
Oct 25 00:03:50 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 25 00:03:50 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
Oct 26 07:28:48 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 26 07:28:48 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
Oct 26 07:29:19 ip-172-31-12-247 systemd[1]: Stopping mosquitto.service - Mosquitto MQTT Broker...
Oct 26 07:29:19 ip-172-31-12-247 systemd[1]: mosquitto.service: Deactivated successfully.
Oct 26 07:29:19 ip-172-31-12-247 systemd[1]: Stopped mosquitto.service - Mosquitto MQTT Broker.
Oct 26 07:29:19 ip-172-31-12-247 systemd[1]: mosquitto.service: Consumed 1min 9.018s CPU time over 1d 21h 45min 37.722s wall clock time, 6.3M memory peak.
Oct 26 07:29:19 ip-172-31-12-247 systemd[1]: Starting mosquitto.service - Mosquitto MQTT Broker...
Oct 26 07:29:19 ip-172-31-12-247 mosquitto[89110]: 1792999759: Loading config file /etc/mosquitto/conf.d/mqtt.conf
Oct 26 07:29:19 ip-172-31-12-247 mosquitto[89110]: 1792999759: Loading config file /etc/mosquitto/conf.d/tls.conf
Oct 26 07:29:19 ip-172-31-12-247 systemd[1]: Started mosquitto.service - Mosquitto MQTT Broker.
Oct 27 00:01:13 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 27 00:01:13 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
Oct 28 00:18:37 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 28 00:18:37 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
Oct 29 00:45:37 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 29 00:45:37 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
Oct 30 00:58:13 ip-172-31-12-247 systemd[1]: Reloading mosquitto.service - Mosquitto MQTT Broker...
Oct 30 00:58:13 ip-172-31-12-247 systemd[1]: Reloaded mosquitto.service - Mosquitto MQTT Broker.
Oct 30 10:24:42 ip-172-31-12-247 systemd[1]: Stopping mosquitto.service - Mosquitto MQTT Broker...
Oct 30 10:24:42 ip-172-31-12-247 systemd[1]: mosquitto.service: Deactivated successfully.
Oct 30 10:24:42 ip-172-31-12-247 systemd[1]: Stopped mosquitto.service - Mosquitto MQTT Broker.
Oct 30 10:24:42 ip-172-31-12-247 systemd[1]: mosquitto.service: Consumed 2min 32.701s CPU time over 4d 2h 55min 22.506s wall clock time, 9.6M memory peak.
Oct 30 10:24:42 ip-172-31-12-247 systemd[1]: Starting mosquitto.service - Mosquitto MQTT Broker...
Oct 30 10:24:42 ip-172-31-12-247 mosquitto[105962]: 1793355882: Loading config file /etc/mosquitto/conf.d/mqtt.conf
Oct 30 10:24:42 ip-172-31-12-247 mosquitto[105962]: 1793355882: Loading config file /etc/mosquitto/conf.d/tls.conf
Oct 30 10:24:42 ip-172-31-12-247 systemd[1]: Started mosquitto.service - Mosquitto MQTT Broker.
ubuntu@ip-172-31-12-247:~$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       6.7G  2.9G  3.8G  43% /
ubuntu@ip-172-31-12-247:~$ sudo apt update
sudo apt install -y postgresql
Hit:1 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute InRelease
Get:2 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates InRelease [137 kB]
Get:3 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-backports InRelease [137 kB]
Get:4 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates/main amd64v3 Packages [804 kB]
Get:5 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates/main amd64 Components [110 kB]
Get:6 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates/universe amd64 Components [201 kB]
Get:7 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-backports/universe amd64 Components [1056 B]
Get:8 http://security.ubuntu.com/ubuntu resolute-security InRelease [137 kB]
Get:9 http://security.ubuntu.com/ubuntu resolute-security/main amd64 Components [46.7 kB]
Get:10 http://security.ubuntu.com/ubuntu resolute-security/universe amd64 Components [55.5 kB]
Fetched 1630 kB in 2s (1034 kB/s)
29 packages can be upgraded. Run 'apt list --upgradable' to see them.
The following package was automatically installed and is no longer required:
  pollinate
Use 'sudo apt autoremove' to remove it.

Installing:
  postgresql

Installing dependencies:
  libcommon-sense-perl  libjson-xs-perl  libtypes-serialiser-perl  postgresql-18      postgresql-client-18      postgresql-common
  libjson-perl          libpq5           liburing2                 postgresql-18-jit  postgresql-client-common  ssl-cert

Suggested packages:
  libpq-oauth  postgresql-doc  postgresql-doc-18

Summary:
  Upgrading: 0, Installing: 13, Removing: 0, Not Upgrading: 29
  Download size: 18.4 MB
  Space needed: 52.4 MB / 4058 MB available

Get:1 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute/main amd64v3 libjson-perl all 4.10000-1 [81.9 kB]
Get:2 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute/main amd64v3 postgresql-client-common all 290ubuntu1 [49.4 kB]
Get:3 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute/main amd64v3 ssl-cert all 1.1.3ubuntu2 [18.8 kB]
Get:4 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute/main amd64v3 postgresql-common all 290ubuntu1 [101 kB]
Get:5 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute/main amd64v3 libcommon-sense-perl amd64 3.75-3build5 [20.5 kB]
Get:6 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute/main amd64v3 libtypes-serialiser-perl all 1.01-1 [11.6 kB]
Get:7 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute/main amd64v3 libjson-xs-perl amd64 4.040-1 [84.5 kB]
Get:8 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates/main amd64v3 libpq5 amd64 18.6-0ubuntu0.26.04.1 [164 kB]
Get:9 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute/main amd64v3 liburing2 amd64 2.14-1 [25.4 kB]
Get:10 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates/main amd64v3 postgresql-client-18 amd64 18.6-0ubuntu0.26.04.1 [1395 kB]
Get:11 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates/main amd64v3 postgresql-18 amd64 18.6-0ubuntu0.26.04.1 [6009 kB]
Get:12 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute/main amd64v3 postgresql all 18+290ubuntu1 [18.6 kB]
Get:13 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates/main amd64v3 postgresql-18-jit amd64 18.6-0ubuntu0.26.04.1 [10.4 MB]
Fetched 18.4 MB in 0s (88.8 MB/s)
Preconfiguring packages ...
/var/cache/debconf/tmp.ci/postgresql.config.UyF7Ej: 12: pg_lsclusters: not found
Selecting previously unselected package libjson-perl.
(Reading database ... 124313 files and directories currently installed.)
Preparing to unpack .../00-libjson-perl_4.10000-1_all.deb ...
Unpacking libjson-perl (4.10000-1) ...
Selecting previously unselected package postgresql-client-common.
Preparing to unpack .../01-postgresql-client-common_290ubuntu1_all.deb ...
Unpacking postgresql-client-common (290ubuntu1) ...
Selecting previously unselected package ssl-cert.
Preparing to unpack .../02-ssl-cert_1.1.3ubuntu2_all.deb ...
Unpacking ssl-cert (1.1.3ubuntu2) ...
Selecting previously unselected package postgresql-common.
Preparing to unpack .../03-postgresql-common_290ubuntu1_all.deb ...
Adding 'diversion of /usr/bin/pg_config to /usr/bin/pg_config.libpq-dev by postgresql-common'
Unpacking postgresql-common (290ubuntu1) ...
Selecting previously unselected package libcommon-sense-perl:amd64.
Preparing to unpack .../04-libcommon-sense-perl_3.75-3build5_amd64v3.deb ...
Unpacking libcommon-sense-perl:amd64 (3.75-3build5) ...
Selecting previously unselected package libtypes-serialiser-perl.
Preparing to unpack .../05-libtypes-serialiser-perl_1.01-1_all.deb ...
Unpacking libtypes-serialiser-perl (1.01-1) ...
Selecting previously unselected package libjson-xs-perl.
Preparing to unpack .../06-libjson-xs-perl_4.040-1_amd64v3.deb ...
Unpacking libjson-xs-perl (4.040-1) ...
Selecting previously unselected package libpq5:amd64.
Preparing to unpack .../07-libpq5_18.6-0ubuntu0.26.04.1_amd64v3.deb ...
Unpacking libpq5:amd64 (18.6-0ubuntu0.26.04.1) ...
Selecting previously unselected package liburing2:amd64.
Preparing to unpack .../08-liburing2_2.14-1_amd64v3.deb ...
Unpacking liburing2:amd64 (2.14-1) ...
Selecting previously unselected package postgresql-client-18.
Preparing to unpack .../09-postgresql-client-18_18.6-0ubuntu0.26.04.1_amd64v3.deb ...
Unpacking postgresql-client-18 (18.6-0ubuntu0.26.04.1) ...
Selecting previously unselected package postgresql-18.
Preparing to unpack .../10-postgresql-18_18.6-0ubuntu0.26.04.1_amd64v3.deb ...
Unpacking postgresql-18 (18.6-0ubuntu0.26.04.1) ...
Selecting previously unselected package postgresql.
Preparing to unpack .../11-postgresql_18+290ubuntu1_all.deb ...
Unpacking postgresql (18+290ubuntu1) ...
Selecting previously unselected package postgresql-18-jit.
Preparing to unpack .../12-postgresql-18-jit_18.6-0ubuntu0.26.04.1_amd64v3.deb ...
Unpacking postgresql-18-jit (18.6-0ubuntu0.26.04.1) ...
Setting up postgresql-client-common (290ubuntu1) ...
Setting up libpq5:amd64 (18.6-0ubuntu0.26.04.1) ...
Setting up libcommon-sense-perl:amd64 (3.75-3build5) ...
Setting up ssl-cert (1.1.3ubuntu2) ...
Created symlink '/etc/systemd/system/multi-user.target.wants/ssl-cert.service' → '/usr/lib/systemd/system/ssl-cert.service'.
Setting up libtypes-serialiser-perl (1.01-1) ...
Setting up libjson-perl (4.10000-1) ...
Setting up liburing2:amd64 (2.14-1) ...
Setting up libjson-xs-perl (4.040-1) ...
Setting up postgresql-client-18 (18.6-0ubuntu0.26.04.1) ...
update-alternatives: using /usr/share/postgresql/18/man/man1/psql.1.gz to provide /usr/share/man/man1/psql.1.gz (psql.1.gz) in auto mode
Setting up postgresql-common (290ubuntu1) ...
Creating config file /etc/postgresql-common/createcluster.conf with new version
Building PostgreSQL dictionaries from installed myspell/hunspell packages...
Removing obsolete dictionary files:
Created symlink '/etc/systemd/system/multi-user.target.wants/postgresql.service' → '/usr/lib/systemd/system/postgresql.service'.
Setting up postgresql-18 (18.6-0ubuntu0.26.04.1) ...
Creating new PostgreSQL cluster 18/main ...
/usr/lib/postgresql/18/bin/initdb -D /var/lib/postgresql/18/main --auth-local peer --auth-host scram-sha-256 --no-instructions
The files belonging to this database system will be owned by user "postgres".
This user must also own the server process.

The database cluster will be initialized with locale "C.UTF-8".
The default database encoding has accordingly been set to "UTF8".
The default text search configuration will be set to "english".

Data page checksums are enabled.

fixing permissions on existing directory /var/lib/postgresql/18/main ... ok
creating subdirectories ... ok
selecting dynamic shared memory implementation ... posix
selecting default "max_connections" ... 100
selecting default "shared_buffers" ... 128MB
selecting default time zone ... Etc/UTC
creating configuration files ... ok
running bootstrap script ... ok
performing post-bootstrap initialization ... ok
syncing data to disk ... ok
Setting up postgresql-18-jit (18.6-0ubuntu0.26.04.1) ...
Setting up postgresql (18+290ubuntu1) ...
Processing triggers for man-db (2.13.1-1build1) ...
Processing triggers for libc-bin (2.43-2ubuntu2.4) ...
Scanning processes...
Scanning candidates...
Scanning linux images...

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 systemctl restart networkd-dispatcher.service
 systemctl restart systemd-logind.service
 systemctl restart unattended-upgrades.service

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
ubuntu@ip-172-31-12-247:~$ sudo systemctl enable --now postgresql
Synchronizing state of postgresql.service with SysV service script with /usr/lib/systemd/systemd-sysv-install.
Executing: /usr/lib/systemd/systemd-sysv-install enable postgresql
ubuntu@ip-172-31-12-247:~$ sudo systemctl status postgresql --no-pager
● postgresql.service - PostgreSQL RDBMS
     Loaded: loaded (/usr/lib/systemd/system/postgresql.service; enabled; preset: enabled)
     Active: active (exited) since Fri 2026-10-30 10:31:35 UTC; 2min 28s ago
 Invocation: 53d4434d43fe45ce99d96e5761f24eea
   Main PID: 107558 (code=exited, status=0/SUCCESS)
   Mem peak: 2M
        CPU: 6ms

Oct 30 10:31:35 ip-172-31-12-247 systemd[1]: Starting postgresql.service - PostgreSQL RDBMS...
Oct 30 10:31:35 ip-172-31-12-247 systemd[1]: Finished postgresql.service - PostgreSQL RDBMS.
ubuntu@ip-172-31-12-247:~$ psql --version
psql (PostgreSQL) 18.6 (Ubuntu 18.6-0ubuntu0.26.04.1)
ubuntu@ip-172-31-12-247:~$ pg_lsclusters
Ver Cluster Port Status Owner    Data directory              Log file
18  main    5432 online postgres /var/lib/postgresql/18/main /var/log/postgresql/postgresql-18-main.log
ubuntu@ip-172-31-12-247:~$ sudo -u postgres psql -c "SELECT version();"
                                                             version
---------------------------------------------------------------------------------------------------------------------------------
 PostgreSQL 18.6 (Ubuntu 18.6-0ubuntu0.26.04.1) on x86_64-pc-linux-gnu, compiled by gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0, 64-bit
(1 row)

ubuntu@ip-172-31-12-247:~$ sudo ss -ltnp | grep 5432
LISTEN 0      200        127.0.0.1:5432      0.0.0.0:*    users:(("postgres",pid=108461,fd=6))
ubuntu@ip-172-31-12-247:~$ sudo -u postgres psql
psql (18.6 (Ubuntu 18.6-0ubuntu0.26.04.1))
Type "help" for help.

postgres=# CREATE ROLE tbls_app LOGIN;client_loop: send disconnect: Connection reset

C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Fri Oct 30 10:59:00 UTC 2026

  System load:  0.0               Temperature:           -273.1 C
  Usage of /:   44.0% of 6.61GB   Processes:             140
  Memory usage: 34%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Fri Oct 30 10:22:05 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ sudo -u postgres psql
psql (18.6 (Ubuntu 18.6-0ubuntu0.26.04.1))
Type "help" for help.

postgres=# CREATE ROLE tbls_app LOGIN;
CREATE ROLE
postgres=# \password tbls_app
Enter new password for user "tbls_app":
Enter it again:
postgres=# CREATE DATABASE tbls_iot OWNER tbls_app;
CREATE DATABASE
postgres=# \q
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -U tbls_app -d tbls_iot -W
Password:
psql (18.6 (Ubuntu 18.6-0ubuntu0.26.04.1))
SSL connection (protocol: TLSv1.3, cipher: TLS_AES_256_GCM_SHA384, compression: off, ALPN: postgresql)
Type "help" for help.

tbls_iot=> SELECT current_database(), current_user;
 current_database | current_user
------------------+--------------
 tbls_iot         | tbls_app
(1 row)

tbls_iot=> \q
ubuntu@ip-172-31-12-247:~$ ls -lh /home/ubuntu/tbls_iot_full.backup
-rw-rw-r-- 1 ubuntu ubuntu 30K Oct 30 11:09 /home/ubuntu/tbls_iot_full.backup
ubuntu@ip-172-31-12-247:~$ sudo -u postgres psql -c "
SELECT
    (SELECT COUNT(*) FROM pg_roles
     WHERE rolname = 'tbls_app') AS role_exists,
    (SELECT COUNT(*) FROM pg_database
     WHERE datname = 'tbls_iot') AS database_exists,
    (SELECT pg_get_userbyid(datdba)
     FROM pg_database
     WHERE datname = 'tbls_iot') AS database_owner;
"
 role_exists | database_exists | database_owner
-------------+-----------------+----------------
           1 |               1 | tbls_app
(1 row)

ubuntu@ip-172-31-12-247:~$ sudo -u postgres psql
psql (18.6 (Ubuntu 18.6-0ubuntu0.26.04.1))
Type "help" for help.

postgres=# \password tbls_app
Enter new password for user "tbls_app":
Enter it again:
Passwords didn't match.
postgres=# \password tbls_app
Enter new password for user "tbls_app":
Enter it again:
postgres=# \q
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -p 5432 -U tbls_app -d tbls_iot -W
Password:
psql (18.6 (Ubuntu 18.6-0ubuntu0.26.04.1))
SSL connection (protocol: TLSv1.3, cipher: TLS_AES_256_GCM_SHA384, compression: off, ALPN: postgresql)
Type "help" for help.

tbls_iot=> SELECT current_database(), current_user;
 current_database | current_user
------------------+--------------
 tbls_iot         | tbls_app
(1 row)

tbls_iot=> \q
ubuntu@ip-172-31-12-247:~$ pg_restore \
  -h 127.0.0.1 \
  -p 5432 \
  -U tbls_app \
  -d tbls_iot \
  --no-owner \
  --no-acl \
  --exit-on-error \
  --single-transaction \
  --verbose \
  /home/ubuntu/tbls_iot_full.backup
pg_restore: connecting to database for restore
Password:
pg_restore: executing SELECT pg_catalog.set_config('search_path', '', false);
pg_restore: creating FUNCTION "public.update_users_updated_at()"
pg_restore: creating TABLE "public.device_commands"
pg_restore: creating TABLE "public.device_config_commands"
pg_restore: creating TABLE "public.device_configs"
pg_restore: creating TABLE "public.device_states"
pg_restore: creating TABLE "public.devices"
pg_restore: creating SEQUENCE "public.devices_id_seq"
pg_restore: creating SEQUENCE OWNED BY "public.devices_id_seq"
pg_restore: creating TABLE "public.solar_hourly_readings"
pg_restore: creating SEQUENCE "public.solar_hourly_readings_id_seq"
pg_restore: creating SEQUENCE OWNED BY "public.solar_hourly_readings_id_seq"
pg_restore: creating TABLE "public.user_sessions"
pg_restore: creating TABLE "public.users"
pg_restore: creating SEQUENCE "public.users_id_seq"
pg_restore: creating SEQUENCE OWNED BY "public.users_id_seq"
pg_restore: creating DEFAULT "public.devices id"
pg_restore: creating DEFAULT "public.solar_hourly_readings id"
pg_restore: creating DEFAULT "public.users id"
pg_restore: processing data for table "public.device_commands"
pg_restore: processing data for table "public.device_config_commands"
pg_restore: processing data for table "public.device_configs"
pg_restore: processing data for table "public.device_states"
pg_restore: processing data for table "public.devices"
pg_restore: processing data for table "public.solar_hourly_readings"
pg_restore: processing data for table "public.user_sessions"
pg_restore: processing data for table "public.users"
pg_restore: executing SEQUENCE SET devices_id_seq
pg_restore: executing SEQUENCE SET solar_hourly_readings_id_seq
pg_restore: executing SEQUENCE SET users_id_seq
pg_restore: creating CONSTRAINT "public.device_commands device_commands_pkey"
pg_restore: creating CONSTRAINT "public.device_config_commands device_config_commands_pkey"
pg_restore: creating CONSTRAINT "public.device_configs device_configs_pkey"
pg_restore: creating CONSTRAINT "public.device_states device_states_pkey"
pg_restore: creating CONSTRAINT "public.devices devices_device_id_key"
pg_restore: creating CONSTRAINT "public.devices devices_pkey"
pg_restore: creating CONSTRAINT "public.user_sessions session_pkey"
pg_restore: creating CONSTRAINT "public.solar_hourly_readings solar_hourly_readings_device_id_hour_start_key"
pg_restore: creating CONSTRAINT "public.solar_hourly_readings solar_hourly_readings_pkey"
pg_restore: creating CONSTRAINT "public.users users_pkey"
pg_restore: creating INDEX "public.IDX_session_expire"
pg_restore: creating INDEX "public.idx_device_commands_device_created"
pg_restore: creating INDEX "public.idx_device_config_commands_device"
pg_restore: creating INDEX "public.idx_solar_hourly_device_time"
pg_restore: creating INDEX "public.idx_users_email_unique"
pg_restore: creating INDEX "public.users_email_unique"
pg_restore: creating TRIGGER "public.users trg_users_updated_at"
pg_restore: creating FK CONSTRAINT "public.solar_hourly_readings solar_hourly_readings_device_id_fkey"
pg_restore: creating FK CONSTRAINT "public.users users_created_by_fkey"
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -U tbls_app -d tbls_iot -W
Password:
psql (18.6 (Ubuntu 18.6-0ubuntu0.26.04.1))
SSL connection (protocol: TLSv1.3, cipher: TLS_AES_256_GCM_SHA384, compression: off, ALPN: postgresql)
Type "help" for help.

tbls_iot=> SELECT 'users' AS table_name, COUNT(*) FROM users
UNION ALL
SELECT 'devices', COUNT(*) FROM devices
UNION ALL
SELECT 'device_commands', COUNT(*) FROM device_commands
UNION ALL
SELECT 'device_config_commands', COUNT(*) FROM device_config_commands
UNION ALL
SELECT 'device_configs', COUNT(*) FROM device_configs
UNION ALL
SELECT 'device_states', COUNT(*) FROM device_states
UNION ALL
SELECT 'solar_hourly_readings', COUNT(*) FROM solar_hourly_readings
UNION ALL
SELECT 'user_sessions', COUNT(*) FROM user_sessions;
       table_name       | count
------------------------+-------
 users                  |    16
 devices                |     2
 device_commands        |   156
 device_config_commands |    12
 device_configs         |     1
 device_states          |     2
 solar_hourly_readings  |     0
 user_sessions          |     1
(8 rows)

tbls_iot=> ANALYZE;
WARNING:  permission denied to analyze "pg_authid", skipping it
WARNING:  permission denied to analyze "pg_subscription", skipping it
WARNING:  permission denied to analyze "pg_database", skipping it
WARNING:  permission denied to analyze "pg_db_role_setting", skipping it
WARNING:  permission denied to analyze "pg_tablespace", skipping it
WARNING:  permission denied to analyze "pg_auth_members", skipping it
WARNING:  permission denied to analyze "pg_shdepend", skipping it
WARNING:  permission denied to analyze "pg_shdescription", skipping it
WARNING:  permission denied to analyze "pg_replication_origin", skipping it
WARNING:  permission denied to analyze "pg_shseclabel", skipping it
WARNING:  permission denied to analyze "pg_parameter_acl", skipping it
ANALYZE
tbls_iot=> \q
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -p 5432 -U postgres -d tbls_iot
Password for user postgres:
psql: error: connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -p 5432 -U postgres -d tbls_iot
Password for user postgres:
psql: error: connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -p 5432 -U postgres -d tbls_iot
Password for user postgres:
psql: error: connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -p 5432 -U postgres -d tbls_iot
Password for user postgres:
psql: error: connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -U tbls_app -d tbls_iot -W
Password:
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -p 5432 -U postgres -d tbls_iot
Password for user postgres:
psql: error: connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -p 5432 -U postgres -d tbls_iot
Password for user postgres:
psql: error: connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -p 5432 -U postgres -d tbls_iot
Password for user postgres:
psql: error: connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -p 5432 -U tbls_app -d tbls_iot -W
Password:
psql (18.6 (Ubuntu 18.6-0ubuntu0.26.04.1))
SSL connection (protocol: TLSv1.3, cipher: TLS_AES_256_GCM_SHA384, compression: off, ALPN: postgresql)
Type "help" for help.

tbls_iot=> SELECT 'users' AS table_name, COUNT(*) FROM users
UNION ALL
SELECT 'devices', COUNT(*) FROM devices
UNION ALL
SELECT 'device_commands', COUNT(*) FROM device_commands
UNION ALL
SELECT 'device_config_commands', COUNT(*) FROM device_config_commands
UNION ALL
SELECT 'device_configs', COUNT(*) FROM device_configs
UNION ALL
SELECT 'device_states', COUNT(*) FROM device_states
UNION ALL
SELECT 'solar_hourly_readings', COUNT(*) FROM solar_hourly_readings
UNION ALL
SELECT 'user_sessions', COUNT(*) FROM user_sessions;
       table_name       | count
------------------------+-------
 users                  |    16
 devices                |     2
 device_commands        |   156
 device_config_commands |    12
 device_configs         |     1
 device_states          |     2
 solar_hourly_readings  |     0
 user_sessions          |     1
(8 rows)

tbls_iot=> sudo -u postgres psql -d tbls_iot
tbls_iot-> \q
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -p 5432 -U postgres -d tbls_iot
Password for user postgres:
psql: error: connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
connection to server at "127.0.0.1", port 5432 failed: FATAL:  password authentication failed for user "postgres"
ubuntu@ip-172-31-12-247:~$ sudo -u postgres psql -d tbls_iot
psql (18.6 (Ubuntu 18.6-0ubuntu0.26.04.1))
Type "help" for help.

tbls_iot=# \password postgres
Enter new password for user "postgres":
Enter it again:
tbls_iot=# \q
ubuntu@ip-172-31-12-247:~$ psql -h 127.0.0.1 -p 5432 -U postgres -d tbls_iot
Password for user postgres:
psql (18.6 (Ubuntu 18.6-0ubuntu0.26.04.1))
SSL connection (protocol: TLSv1.3, cipher: TLS_AES_256_GCM_SHA384, compression: off, ALPN: postgresql)
Type "help" for help.

tbls_iot=# SELECT 'users' AS table_name, COUNT(*) FROM users
UNION ALL
SELECT 'devices', COUNT(*) FROM devices
UNION ALL
SELECT 'device_commands', COUNT(*) FROM device_commands
UNION ALL
SELECT 'device_config_commands', COUNT(*) FROM device_config_commands
UNION ALL
SELECT 'device_configs', COUNT(*) FROM device_configs
UNION ALL
SELECT 'device_states', COUNT(*) FROM device_states
UNION ALL
SELECT 'solar_hourly_readings', COUNT(*) FROM solar_hourly_readings
UNION ALL
SELECT 'user_sessions', COUNT(*) FROM user_sessions;
       table_name       | count
------------------------+-------
 users                  |    16
 devices                |     2
 device_commands        |   156
 device_config_commands |    12
 device_configs         |     1
 device_states          |     2
 solar_hourly_readings  |     0
 user_sessions          |     1
(8 rows)

tbls_iot=# client_loop: send disconnect: Connection reset

C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Fri Oct 30 11:47:24 UTC 2026

  System load:  0.03              Temperature:           -273.1 C
  Usage of /:   44.3% of 6.61GB   Processes:             139
  Memory usage: 33%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Fri Oct 30 10:59:01 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ sudo apt update
sudo apt install -y curl ca-certificates
Hit:1 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute InRelease
Hit:2 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates InRelease
Hit:3 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-backports InRelease
Hit:4 http://security.ubuntu.com/ubuntu resolute-security InRelease
29 packages can be upgraded. Run 'apt list --upgradable' to see them.
curl is already the newest version (8.18.0-1ubuntu2.8).
curl set to manually installed.
ca-certificates is already the newest version (20260816ubuntu0.26.04.1).
ca-certificates set to manually installed.
The following package was automatically installed and is no longer required:
  pollinate
Use 'sudo apt autoremove' to remove it.

Summary:
  Upgrading: 0, Installing: 0, Removing: 0, Not Upgrading: 29
ubuntu@ip-172-31-12-247:~$ curl -fsSL https://deb.nodesource.com/setup_24.x -o /tmp/nodesource_setup.sh

sudo -E bash /tmp/nodesource_setup.sh
sudo: preserving the entire environment is not supported, '-E' is ignored
2026-10-30 11:47:42 - Installing pre-requisites
Hit:1 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute InRelease
Hit:2 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates InRelease
Hit:3 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-backports InRelease
Hit:4 http://security.ubuntu.com/ubuntu resolute-security InRelease
29 packages can be upgraded. Run 'apt list --upgradable' to see them.
ca-certificates is already the newest version (20260816ubuntu0.26.04.1).
curl is already the newest version (8.18.0-1ubuntu2.8).
gnupg is already the newest version (2.4.8-4ubuntu3.1).
gnupg set to manually installed.
The following package was automatically installed and is no longer required:
  pollinate
Use 'sudo apt autoremove' to remove it.

Installing:
  apt-transport-https

Summary:
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 29
  Download size: 3928 B
  Space needed: 36.9 kB / 3937 MB available

Get:1 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute/universe amd64v3 apt-transport-https all 3.2.0 [3928 B]
Fetched 3928 B in 0s (245 kB/s)
Selecting previously unselected package apt-transport-https.
(Reading database ... 126299 files and directories currently installed.)
Preparing to unpack .../apt-transport-https_3.2.0_all.deb ...
Unpacking apt-transport-https (3.2.0) ...
Setting up apt-transport-https (3.2.0) ...
Scanning processes...
Scanning candidates...
Scanning linux images...

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 systemctl restart networkd-dispatcher.service
 systemctl restart systemd-logind.service
 systemctl restart unattended-upgrades.service

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
Hit:1 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute InRelease
Hit:2 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates InRelease
Hit:3 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-backports InRelease
Get:4 https://deb.nodesource.com/node_24.x nodistro InRelease [12.1 kB]
Get:5 https://deb.nodesource.com/node_24.x nodistro/main amd64 Packages [10.1 kB]
Hit:6 http://security.ubuntu.com/ubuntu resolute-security InRelease
Fetched 22.2 kB in 0s (47.9 kB/s)
29 packages can be upgraded. Run 'apt list --upgradable' to see them.
2026-10-30 11:47:51 - Repository configured successfully.
2026-10-30 11:47:51 - To install Node.js, run: apt install nodejs -y
2026-10-30 11:47:51 - You can use N|solid Runtime as a node.js alternative
2026-10-30 11:47:51 - To install N|solid Runtime, run: apt install nsolid -y

ubuntu@ip-172-31-12-247:~$ sudo apt install -y nodejs
The following package was automatically installed and is no longer required:
  pollinate
Use 'sudo apt autoremove' to remove it.

Installing:
  nodejs

Summary:
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 29
  Download size: 39.5 MB
  Space needed: 246 MB / 3936 MB available

Get:1 https://deb.nodesource.com/node_24.x nodistro/main amd64 nodejs amd64 24.22.2-1nodesource1 [39.5 MB]
Fetched 39.5 MB in 1s (51.2 MB/s)
Selecting previously unselected package nodejs.
(Reading database ... 126303 files and directories currently installed.)
Preparing to unpack .../nodejs_24.22.2-1nodesource1_amd64.deb ...
Unpacking nodejs (24.22.2-1nodesource1) ...
Setting up nodejs (24.22.2-1nodesource1) ...
Processing triggers for man-db (2.13.1-1build1) ...
Scanning processes...
Scanning candidates...
Scanning linux images...

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 systemctl restart networkd-dispatcher.service
 systemctl restart systemd-logind.service
 systemctl restart unattended-upgrades.service

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
ubuntu@ip-172-31-12-247:~$ node -v
npm -v
v24.22.2
11.19.1
ubuntu@ip-172-31-12-247:~$ free -h
df -h /
               total        used        free      shared  buff/cache   available
Mem:           908Mi       398Mi       182Mi        34Mi       490Mi       509Mi
Swap:             0B          0B          0B
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       6.7G  3.2G  3.5G  49% /
ubuntu@ip-172-31-12-247:~$ client_loop: send disconnect: Connection reset

C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Fri Oct 30 11:58:19 UTC 2026

  System load:  0.0               Temperature:           -273.1 C
  Usage of /:   48.0% of 6.61GB   Processes:             144
  Memory usage: 35%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Fri Oct 30 11:47:25 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ sudo apt install -y unzip

sudo mkdir -p /opt/tbls-backend

sudo chown ubuntu:ubuntu /opt/tbls-backend

unzip -q /home/ubuntu/Backend_deploy.zip -d /opt/tbls-backend
The following package was automatically installed and is no longer required:
  pollinate
Use 'sudo apt autoremove' to remove it.

Installing:
  unzip

Suggested packages:
  zip

Summary:
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 29
  Download size: 181 kB
  Space needed: 430 kB / 3677 MB available

Get:1 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute/main amd64v3 unzip amd64 6.0-29ubuntu1 [181 kB]
Fetched 181 kB in 0s (10.3 MB/s)
Selecting previously unselected package unzip.
(Reading database ... 132182 files and directories currently installed.)
Preparing to unpack .../unzip_6.0-29ubuntu1_amd64v3.deb ...
Unpacking unzip (6.0-29ubuntu1) ...
Setting up unzip (6.0-29ubuntu1) ...
Processing triggers for man-db (2.13.1-1build1) ...
Scanning processes...
Scanning candidates...
Scanning linux images...

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 systemctl restart networkd-dispatcher.service
 systemctl restart systemd-logind.service
 systemctl restart unattended-upgrades.service

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
ubuntu@ip-172-31-12-247:~$ cd /opt/tbls-backend

ls -la

ls -la src

cat package.json
total 228
drwxr-xr-x  3 ubuntu ubuntu   4096 Oct 30 11:58 .
drwxr-xr-x  3 root   root     4096 Oct 30 11:58 ..
-rw-------  1 ubuntu ubuntu    784 Oct 30 11:54 .env.example
-rw-------  1 ubuntu ubuntu     70 Oct 30 11:54 .gitignore
-rw-------  1 ubuntu ubuntu    678 Oct 30 11:54 LICENSE
-rw-------  1 ubuntu ubuntu    132 Oct 30 11:54 nodemon.json
-rw-------  1 ubuntu ubuntu 191961 Oct 30 11:54 package-lock.json
-rw-------  1 ubuntu ubuntu   1572 Oct 30 11:54 package.json
drwxrwxr-x 12 ubuntu ubuntu   4096 Oct 30 11:58 src
-rw-------  1 ubuntu ubuntu   1225 Oct 30 11:54 tsconfig.json
-rw-------  1 ubuntu ubuntu    284 Oct 30 11:54 vercel.json
total 52
drwxrwxr-x 12 ubuntu ubuntu 4096 Oct 30 11:58 .
drwxr-xr-x  3 ubuntu ubuntu 4096 Oct 30 11:58 ..
drwxrwxr-x  2 ubuntu ubuntu 4096 Oct 30 11:58 config
drwxrwxr-x  3 ubuntu ubuntu 4096 Oct 30 11:58 constant
drwxrwxr-x  2 ubuntu ubuntu 4096 Oct 30 11:58 controller
drwxrwxr-x  4 ubuntu ubuntu 4096 Oct 30 11:58 helpers
-rw-------  1 ubuntu ubuntu 3380 Oct 30 11:54 index.ts
drwxrwxr-x  2 ubuntu ubuntu 4096 Oct 30 11:58 middleware
drwxrwxr-x  2 ubuntu ubuntu 4096 Oct 30 11:58 models
drwxrwxr-x  2 ubuntu ubuntu 4096 Oct 30 11:58 routes
drwxrwxr-x  2 ubuntu ubuntu 4096 Oct 30 11:58 sockets
drwxrwxr-x  2 ubuntu ubuntu 4096 Oct 30 11:58 types
drwxrwxr-x  6 ubuntu ubuntu 4096 Oct 30 11:58 utils
{
  "name": "server",
  "version": "1.0.0",
  "description": "",
  "main": "dist/index.js",
  "scripts": {
    "ts.check": "tsc --project tsconfig.json",
    "add-build": "git add dist",
    "test": "echo \"Error: no test specified\" && exit 1",
    "start": "node dist/index.js",
    "dev": "nodemon --watch src --ext ts --exec tsx src/index.ts",
    "build": "tsc"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "type": "module",
  "devDependencies": {
    "@types/bcrypt": "^6.0.0",
    "@types/connect-pg-simple": "^7.0.3",
    "@types/cookie-parser": "^1.4.9",
    "@types/cors": "^2.8.19",
    "@types/crypto-js": "^4.2.2",
    "@types/express": "^5.0.3",
    "@types/express-session": "^1.19.0",
    "@types/jsonwebtoken": "^9.0.10",
    "@types/mongoose": "^5.11.96",
    "@types/node": "^24.7.2",
    "@types/nodemailer": "^7.0.2",
    "@types/pg": "^8.23.1",
    "nodemon": "^3.1.10",
    "ts-node": "^10.9.2",
    "tsx": "^4.23.15",
    "typescript": "^5.9.3"
  },
  "dependencies": {
    "bcrypt": "^6.0.0",
    "bcryptjs": "^3.0.3",
    "connect-pg-simple": "^10.0.0",
    "cookie-parser": "^1.4.7",
    "cors": "^2.8.5",
    "crypto-js": "^4.2.0",
    "dotenv": "^17.2.3",
    "express": "^5.1.0",
    "express-rate-limit": "^8.3.0",
    "express-session": "^1.19.0",
    "google-auth-library": "^10.4.1",
    "jsonwebtoken": "^9.0.2",
    "mongoose": "^8.19.1",
    "mqtt": "^5.16.0",
    "nodemailer": "^7.0.9",
    "pg": "^8.23.1",
    "socket.io": "^4.8.1",
    "zod": "^4.6.5"
  }
}
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ test ! -f .env && echo "No production .env present"
No production .env present
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo ss -ltnp | grep -E ':(1883|8883)\b'
LISTEN 0      100        127.0.0.1:1883      0.0.0.0:*    users:(("mosquitto",pid=105962,fd=5))
LISTEN 0      100          0.0.0.0:8883      0.0.0.0:*    users:(("mosquitto",pid=105962,fd=6))
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ for key in EXPRESS_SESSION_SECRET JWT_SECRET CRYPTO_SECRET COOKIE_SECRET SESSION_SECRET
do
    printf "%s=" "$key"
    openssl rand -hex 32
done
EXPRESS_SESSION_SECRET=dea8efc11fa8675d46d81c2fb34505821d1d7f8bf1dfb19abdc1682b353e4476
JWT_SECRET=cb7b2add0b7cae414bc9500dac6b966d048e6fb78d3a3336d9125da62dd2e5af
CRYPTO_SECRET=89b9110ca0433b938414b2909a94154b94a68e00a5cde5a497a645bfe6b4cfeb
COOKIE_SECRET=90eb3d42c755ac248ca906e63fd59f8dcbe0fb176d8b83f14a1438c12fe1f52f
SESSION_SECRET=f6c53a0a1400df8c83dfaa292334370245f00d89ad0a1dc59b87462d30d1c846
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backend
nano .env
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ chmod 600 .env
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backend

for key in NODE_ENV PORT DB_HOST DB_PORT DB_NAME DB_USER DB_PASSWORD SESSION_SECRET JWT_SECRET CRYPTO_SECRET COOKIE_SECRET EXPRESS_SESSION_SECRET MQTT_URL MQTT_USERNAME MQTT_PASSWORD
do
    if grep -q "^${key}=." .env; then
        echo "$key: SET"
    else
        echo "$key: MISSING"
    fi
done
NODE_ENV: SET
PORT: SET
DB_HOST: SET
DB_PORT: SET
DB_NAME: SET
DB_USER: SET
DB_PASSWORD: SET
SESSION_SECRET: SET
JWT_SECRET: SET
CRYPTO_SECRET: SET
COOKIE_SECRET: SET
EXPRESS_SESSION_SECRET: SET
MQTT_URL: SET
MQTT_USERNAME: SET
MQTT_PASSWORD: SET
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backend
npm ci
npm warn deprecated node-domexception@1.0.0: Use your platform's native DOMException instead

added 362 packages, and audited 363 packages in 11s

34 packages are looking for funding
  run `npm fund` for details

37 vulnerabilities (2 low, 20 moderate, 13 high, 2 critical)

To address issues that do not require attention, run:
  npm audit fix

To address all issues (including breaking changes), run:
  npm audit fix --force

Run `npm audit` for details.
npm warn install-scripts 2 packages have install scripts not yet covered by allowScripts:
npm warn install-scripts   bcrypt@6.0.0 (install: node-gyp-build)
npm warn install-scripts   esbuild@0.28.2 (postinstall: node install.js)
npm warn install-scripts
npm warn install-scripts Run `npm install-scripts ls` to review, or `npm install-scripts approve <pkg>` to allow.
npm notice
npm notice New major version of npm available! 11.19.1 -> 12.2.1
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.1
npm notice To update run: npm install -g npm@12.2.1
npm notice
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ npm run build

> server@1.0.0 build
> tsc

ubuntu@ip-172-31-12-247:/opt/tbls-backend$ npm audit --omit=dev
# npm audit report

body-parser  2.0.0 - 2.3.0
Severity: high
body-parser is vulnerable to denial of service when url encoding is used - https://github.com/advisories/GHSA-wqch-xfxh-vrr4
body-parser vulnerable to denial of service when invalid limit value silently disables size enforcement - https://github.com/advisories/GHSA-v422-hmwv-36x6
body-parser vulnerable to Denial of Service via trailing bytes after a compressed request body - https://github.com/advisories/GHSA-27r3-jxmh-p828
fix available via `npm audit fix`
node_modules/body-parser

engine.io  0.7.8 - 0.7.9 || 4.1.0 - 6.6.9
Severity: high
Socket.IO: Engine.IO Polling Transport Connection Exhaustion - https://github.com/advisories/GHSA-r635-g3xr-vw7x
Socket.IO: Engine.IO WebTransport SID DoS - https://github.com/advisories/GHSA-gr94-w7qr-f4j3
Socket.IO: Engine.IO Protocol Revision Mismatch DoS - https://github.com/advisories/GHSA-2gc4-cqfq-p2gv
Depends on vulnerable versions of ws
fix available via `npm audit fix`
node_modules/engine.io

ip-address  <=10.7.3
Severity: high
ip-address has XSS in Address6 HTML-emitting methods - https://github.com/advisories/GHSA-v2v4-37r5-5v8g
ip-address: Address4 decodes leading-zero octets as decimal while resolvers decode them as octal, allowing SSRF and trust-boundary bypass - https://github.com/advisories/GHSA-mwp4-54f8-5fhr
ip-address: Address6.isLinkLocal() recognizes fe80::/64 rather than fe80::/10, allowing SSRF and trust-boundary bypass to on-link hosts - https://github.com/advisories/GHSA-rpw4-54j3-4h4q
ip-address: isInSubnet() and isHostInSubnet() compare addresses of different families as if they shared an address space, allowing an allowlist check to admit an address outside its range - https://github.com/advisories/GHSA-j6r3-76f7-8jcv
ip-address: Address6 builds a parse diagnostic proportional to the input with no length bound, allowing a single long string to stall or crash the process - https://github.com/advisories/GHSA-h3mg-xc3c-68pw
ip-address: Address6 matches a zone identifier in quadratic time ahead of its length limit, allowing a single long string to stall the process - https://github.com/advisories/GHSA-rxp7-6hxx-x8q5
fix available via `npm audit fix`
node_modules/ip-address
  express-rate-limit  8.0.1 - 8.5.0
  Depends on vulnerable versions of ip-address
  node_modules/express-rate-limit

jws  =4.0.0 || <3.2.3
Severity: high
auth0/node-jws Improperly Verifies HMAC Signature - https://github.com/advisories/GHSA-869p-cjfg-cm3x
auth0/node-jws Improperly Verifies HMAC Signature - https://github.com/advisories/GHSA-869p-cjfg-cm3x
fix available via `npm audit fix`
node_modules/google-auth-library/node_modules/jws
node_modules/gtoken/node_modules/jws
node_modules/jws

mongoose  8.0.0 - 8.24.0
Severity: high
Mongoose's Improper Sanitization of $nor in sanitizeFilter May Allow NoSQL Injection - https://github.com/advisories/GHSA-wpg9-53fq-2r8h
Mongoose: Prototype pollution in mongoose update casting via __proto__-prefixed dotted path (Schema._getSchema/path getter) - https://github.com/advisories/GHSA-664h-wqgq-64gw
fix available via `npm audit fix`
node_modules/mongoose

nodemailer  <=10.1.3
Severity: high
Nodemailer has SMTP command injection due to unsanitized `envelope.size` parameter - https://github.com/advisories/GHSA-c7w3-x93f-qmm8
Nodemailer Vulnerable to SMTP Command Injection via CRLF in Transport name Option (EHLO/HELO)  - https://github.com/advisories/GHSA-vvjj-xcjg-gr5g
Nodemailer: CRLF injection in Nodemailer List-* header comments allows arbitrary message header injection - https://github.com/advisories/GHSA-268h-hp4c-crq3
Nodemailer jsonTransport bypasses disableFileAccess and disableUrlAccess during message normalization - https://github.com/advisories/GHSA-wqvq-jvpq-h66f
Nodemailer’s addressparser is vulnerable to DoS caused by recursive calls - https://github.com/advisories/GHSA-rcmh-qjqh-p98v
Nodemailer: Message-level raw option bypasses disableFileAccess/disableUrlAccess, enabling arbitrary file read and full-response SSRF in the delivered message - https://github.com/advisories/GHSA-p6gq-j5cr-w38f
Nodemailer: resolveContent() on a MailMessage bypasses disableFileAccess/disableUrlAccess when called with the legacy signature - https://github.com/advisories/GHSA-8m3c-c648-2xjj
Nodemailer: IDN/Punycode domain allow-list bypass leads to email delivery to an attacker-controlled domain - https://github.com/advisories/GHSA-wmmp-3585-3rmp
Nodemailer: Quadratic (O(n²)) time complexity in addressparser allows remote denial of service via a crafted address list - https://github.com/advisories/GHSA-2x7j-588g-ccc2
Nodemailer: Recipient-domain validation bypass via RFC 5322 comment mis-parsing leads to email delivery to an attacker-controlled domain - https://github.com/advisories/GHSA-cc9r-2j5m-2m83
Nodemailer: Process-global DNS cache reuses TLS `servername` across transports, enabling cross-tenant SMTP credential disclosure - https://github.com/advisories/GHSA-6vj9-mwq6-2f5v
Nodemailer: Nested structured recipient arrays bypass the parser depth limit and cause stack exhaustion DoS - https://github.com/advisories/GHSA-8vvx-rff5-p5rq
Nodemailer: Quadratic backtracking in the addressparser free-text fallback allows remote denial of service - https://github.com/advisories/GHSA-v53p-9fqp-m79j
Nodemailer: Improper TLS Certificate Validation in OAuth2 Token Fetch Enables Credential Interception - https://github.com/advisories/GHSA-r7g4-qg5f-qqm2
Nodemailer: Quadratic (O(n^2)) DKIM header unfolding lets a large folded header cause remote denial of service during signing - https://github.com/advisories/GHSA-39m8-27wv-hr27
Nodemailer: A nested comment ends early in addressparser, releasing the rest of the comment as a recipient - https://github.com/advisories/GHSA-8c8m-p3m8-cjg8
Nodemailer: A ";" inside a quoted string or comment ends an address group early in addressparser, turning display text into a recipient - https://github.com/advisories/GHSA-m943-m63m-w62w
Nodemailer: A ">" inside a quoted local part ends an angle-addr early in addressparser, delivering to a domain the header does not name - https://github.com/advisories/GHSA-85x2-q946-cp5h
Nodemailer: Quadratic backtracking in SMTP AUTH mechanism detection regexes allows pre-auth remote denial of service - https://github.com/advisories/GHSA-4ffr-jq9g-5ffx
Nodemailer: RFC 5322 comment inside an angle-bracket address is never stripped - https://github.com/advisories/GHSA-g73g-hqqh-jr95
Nodemailer: Quadratic (O(n^2)) SMTP client reply parsing lets a malicious server or MITM cause a pre-auth remote denial of service - https://github.com/advisories/GHSA-4g23-2xm8-66gc
fix available via `npm audit fix --force`
Will install nodemailer@10.3.1, which is a breaking change
node_modules/nodemailer

path-to-regexp  8.0.0 - 8.3.0
Severity: high
path-to-regexp vulnerable to Denial of Service via sequential optional groups - https://github.com/advisories/GHSA-j3q9-mxjg-w52f
path-to-regexp vulnerable to Regular Expression Denial of Service via multiple wildcards - https://github.com/advisories/GHSA-27v5-c462-wpq7
fix available via `npm audit fix`
node_modules/path-to-regexp

proxy-addr  1.1.0 - 2.0.7
Severity: critical
proxy-addr vulnerable to IP spoofing via IPv4-mapped IPv6 trust subnet - https://github.com/advisories/GHSA-jqcg-44mw-7w3h
fix available via `npm audit fix`
node_modules/proxy-addr

qs  <=6.16.0
Severity: moderate
qs's arrayLimit bypass in comma parsing allows denial of service - https://github.com/advisories/GHSA-w7fw-mjwx-w883
qs's arrayLimit bypass in its bracket notation allows DoS via memory exhaustion - https://github.com/advisories/GHSA-6rw7-vpxm-498p
qs has a remotely triggerable DoS: qs.stringify crashes with TypeError on null/undefined entries in comma-format arrays when encodeValuesOnly is set - https://github.com/advisories/GHSA-q8mj-m7cp-5q26
qs: Denial of Service via Attacker Controlled isBuffer - https://github.com/advisories/GHSA-4mjr-xmp4-gh2g
qs : qs.stringify with arrayFormat 'comma' throws an uncaught TypeError on array elements carrying a non-callable own toString (DoS) - https://github.com/advisories/GHSA-6pq8-jhm2-2vcw
fix available via `npm audit fix`
node_modules/qs

socket.io-parser  4.0.0 - 4.2.6
Severity: high
socket.io allows an unbounded number of binary attachments - https://github.com/advisories/GHSA-677m-j7p3-52f9
Socket.IO: Zero-attachment Memory Exhaustion - https://github.com/advisories/GHSA-2m8v-j782-fhvr
fix available via `npm audit fix`
node_modules/socket.io-parser

ws  8.0.0 - 8.20.1
Severity: high
ws: Uninitialized memory disclosure - https://github.com/advisories/GHSA-58qx-3vcg-4xpx
ws: Memory exhaustion DoS from tiny fragments and data chunks - https://github.com/advisories/GHSA-96hv-2xvq-fx4p
fix available via `npm audit fix`
node_modules/ws
  socket.io-adapter  2.5.2 - 2.5.6
  Depends on vulnerable versions of ws
  node_modules/socket.io-adapter

zod  <4.6.6
Severity: high
Zod can exhaust memory while validating oversized constrained collections - https://github.com/advisories/GHSA-mrhx-c7xc-m3w5
fix available via `npm audit fix`
node_modules/zod

14 vulnerabilities (3 moderate, 10 high, 1 critical)

To address issues that do not require attention, run:
  npm audit fix

To address all issues (including breaking changes), run:
  npm audit fix --force
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ test -f dist/index.js && echo "Compiled entry point exists"
Compiled entry point exists
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ grep '^FRONTEND_URL=' .env
FRONTEND_URL=https://tblsmonitor.amplify.app
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backend

cp package.json package.json.before-audit-fix
cp package-lock.json package-lock.json.before-audit-fix
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ npm uninstall nodemailer
npm uninstall --save-dev @types/nodemailer

removed 1 package, and audited 362 packages in 4s

34 packages are looking for funding
  run `npm fund` for details

36 vulnerabilities (2 low, 20 moderate, 12 high, 2 critical)

To address all issues, run:
  npm audit fix

Run `npm audit` for details.
npm warn install-scripts 2 packages have install scripts not yet covered by allowScripts:
npm warn install-scripts   bcrypt@6.0.0 (install: node-gyp rebuild)
npm warn install-scripts   esbuild@0.28.2 (postinstall: node install.js)
npm warn install-scripts
npm warn install-scripts Run `npm install-scripts ls` to review, or `npm install-scripts approve <pkg>` to allow.

removed 81 packages, and audited 281 packages in 1s

32 packages are looking for funding
  run `npm fund` for details

17 vulnerabilities (1 low, 3 moderate, 12 high, 1 critical)

To address all issues, run:
  npm audit fix

Run `npm audit` for details.
npm warn install-scripts 2 packages have install scripts not yet covered by allowScripts:
npm warn install-scripts   bcrypt@6.0.0 (install: node-gyp rebuild)
npm warn install-scripts   esbuild@0.28.2 (postinstall: node install.js)
npm warn install-scripts
npm warn install-scripts Run `npm install-scripts ls` to review, or `npm install-scripts approve <pkg>` to allow.
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ npm audit fix

added 2 packages, removed 6 packages, changed 28 packages, and audited 277 packages in 4s

37 packages are looking for funding
  run `npm fund` for details

found 0 vulnerabilities
npm warn install-scripts 2 packages have install scripts not yet covered by allowScripts:
npm warn install-scripts   bcrypt@6.0.0 (install: node-gyp rebuild)
npm warn install-scripts   esbuild@0.28.2 (postinstall: node install.js)
npm warn install-scripts
npm warn install-scripts Run `npm install-scripts ls` to review, or `npm install-scripts approve <pkg>` to allow.
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ npm audit --omit=dev
found 0 vulnerabilities
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ npm run build

> server@1.0.0 build
> tsc

ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backend

npm uninstall bcrypt

removed 3 packages, and audited 274 packages in 879ms

37 packages are looking for funding
  run `npm fund` for details

found 0 vulnerabilities
npm warn install-scripts 1 package has install scripts not yet covered by allowScripts:
npm warn install-scripts   esbuild@0.28.2 (postinstall: node install.js)
npm warn install-scripts
npm warn install-scripts Run `npm install-scripts ls` to review, or `npm install-scripts approve <pkg>` to allow.
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ npm ls bcrypt bcryptjs
server@1.0.0 /opt/tbls-backend
└── bcryptjs@3.0.3

ubuntu@ip-172-31-12-247:/opt/tbls-backend$ npm audit --omit=dev
npm run build
found 0 vulnerabilities

> server@1.0.0 build
> tsc

ubuntu@ip-172-31-12-247:/opt/tbls-backend$ node --input-type=module <<'NODE'
import "dotenv/config";
import { Pool } from "pg";

const pool = new Pool({
  host: process.env.DB_HOST,
  port: Number(process.env.DB_PORT),
  database: process.env.DB_NAME,
  user: process.env.DB_USER,
  password: process.env.DB_PASSWORD,
  connectionTimeoutMillis: 5000,
  max: 1
});

try {
  const result = await pool.query(`
    SELECT
      current_database() AS database,
      current_user AS db_user,
      (SELECT COUNT(*) FROM users) AS users_count,
      (SELECT COUNT(*) FROM devices) AS devices_count
  `);

  console.log("PostgreSQL connection successful:");
  console.log(result.rows[0]);
} catch (error) {
  console.error("PostgreSQL connection failed:", error.message);
  process.exitCode = 1;
} finally {
  await pool.end();
}
NODE
PostgreSQL connection failed: password authentication failed for user "tbls_app"
ubuntu@ip-172-31-12-247:/opt/tbls-backend$
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backend

set -e

# Generate a fresh 64-character hexadecimal password.
NEW_DB_PASSWORD="$(openssl rand -hex 32)"

# Set the same password for the PostgreSQL application user.
sudo -u postgres psql -v ON_ERROR_STOP=1 <<SQL
ALTER ROLE tbls_app WITH PASSWORD '$NEW_DB_PASSWORD';
SQL

# Update DB_PASSWORD in the production .env automatically.
DB_PASSWORD_TO_SET="$NEW_DB_PASSWORD" node --input-type=module <<'NODE'
import fs from "node:fs";

const password = process.env.DB_PASSWORD_TO_SET;
const envFile = ".env";

if (!password) {
  throw new Error("New database password is missing");
}

let content = fs.readFileSync(envFile, "utf8");

const matches = content.match(/^DB_PASSWORD=/gm) || [];

if (matches.length !== 1) {
  throw new Error("Expected exactly one DB_PASSWORD entry in .env");
}

content = content.replace(
  /^DB_PASSWORD=.*$/m,
  `DB_PASSWORD="${password}"`
);

fs.writeFileSync(envFile, content, { mode: 0o600 });
console.log("Production DB_PASSWORD updated successfully.");
NODE

chmod 600 .env

unset NEW_DB_PASSWORD
ALTER ROLE
Production DB_PASSWORD updated successfully.
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ grep '^DB_PASSWORD=' .env
DB_PASSWORD="cd8b7ed20c56ffb3eb4207692336829d12afb00c72bdbf87899d8556d9274365"
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ node --input-type=module <<'NODE'
import "dotenv/config";
import { Pool } from "pg";

const pool = new Pool({
  host: process.env.DB_HOST,
  port: Number(process.env.DB_PORT),
  database: process.env.DB_NAME,
  user: process.env.DB_USER,
  password: process.env.DB_PASSWORD,
  connectionTimeoutMillis: 5000,
  max: 1
});

try {
  const result = await pool.query(`
    SELECT
      current_database() AS database,
      current_user AS db_user,
      (SELECT COUNT(*) FROM users) AS users_count,
      (SELECT COUNT(*) FROM devices) AS devices_count
  `);

  console.log("PostgreSQL connection successful:");
  console.log(result.rows[0]);
} catch (error) {
  console.error("PostgreSQL connection failed:", error.message);
  process.exitCode = 1;
} finally {
  await pool.end();
}
NODE
PostgreSQL connection successful:
{
  database: 'tbls_iot',
  db_user: 'tbls_app',
  users_count: '16',
  devices_count: '2'
}
ubuntu@ip-172-31-12-247:/opt/tbls-backend$
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ node --input-type=module <<'NODE'
import "dotenv/config";
import mqtt from "mqtt";

const client = mqtt.connect(process.env.MQTT_URL, {
  username: process.env.MQTT_USERNAME,
  password: process.env.MQTT_PASSWORD,
  clientId: `tbls-deploy-check-${Date.now()}`,
  clean: true,
  protocolVersion: 4,
  connectTimeout: 10000,
  reconnectPeriod: 0
});

const topics = [
  "tb/+/status",
  "tb/+/config/ack",
  "tb/+/availability"
];

let finished = false;

function finish(error) {
  if (finished) return;
  finished = true;

  if (error) {
    console.error("MQTT test failed:", error.message);
  }

  client.end(true, () => {
    process.exitCode = error ? 1 : 0;
  });
}

const timeout = setTimeout(() => {
  finish(new Error("MQTT connection timed out"));
}, 15000);

client.once("connect", async () => {
  console.log("MQTT authentication successful.");

  for (const topic of topics) {
    try {
      const granted = await new Promise((resolve, reject) => {
        client.subscribe(topic, { qos: 1 }, (error, result) => {
          if (error) return reject(error);
          resolve(result);
        });
      });

      if (!granted?.length || granted.some(item => item.qos === 128)) {
        throw new Error(`Subscription rejected: ${topic}`);
      }

      console.log("Subscription successful:", topic);
    } catch (error) {
      clearTimeout(timeout);
      return finish(error);
    }
  }

  clearTimeout(timeout);
  console.log("All MQTT checks passed.");
  finish();
});

client.once("error", error => {
  clearTimeout(timeout);
  finish(error);
});
NODE
MQTT authentication successful.
Subscription successful: tb/+/status
Subscription successful: tb/+/config/ack
Subscription successful: tb/+/availability
All MQTT checks passed.
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backend

node dist/index.js > /tmp/tbls-backend-test.log 2>&1 &
APP_PID=$!

echo "Backend PID: $APP_PID"
[1] 111487
Backend PID: 111487
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ for i in $(seq 1 15); do
    if ! kill -0 "$APP_PID" 2>/dev/null; then
        echo "Backend exited unexpectedly"
        cat /tmp/tbls-backend-test.log
        exit 1
    fi

    if curl -fsS http://127.0.0.1:4000/api/health; then
        echo
        break
    fi

    sleep 1
done
{"status":"ok"}
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cat /tmp/tbls-backend-test.log
[dotenv@17.2.3] injecting env (19) from .env -- tip: 🔐 encrypt with Dotenvx: https://dotenvx.com
[dotenv@17.2.3] injecting env (0) from .env -- tip: 🔄 add secrets lifecycle management: https://dotenvx.com/ops
[MQTT] Failed to initialize device listener: ENOENT: no such file or directory, open '/opt/tbls-backend/server.crt'
Welcome to TBLS ☘️
Server listening on port 4000
PostgreSQL connected: tbls_iot
Health checked ✅
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ kill "$APP_PID"
wait "$APP_PID" 2>/dev/null || true
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backend

grep '^MQTT_CA_PATH=' .env
MQTT_CA_PATH=./server.crt
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ node --input-type=module <<'NODE'
import fs from "node:fs";

const file = ".env";
let content = fs.readFileSync(file, "utf8");

if (/^MQTT_CA_PATH=/m.test(content)) {
  content = content.replace(/^MQTT_CA_PATH=.*$/m, "MQTT_CA_PATH=");
} else {
  content += "\nMQTT_CA_PATH=\n";
}

fs.writeFileSync(file, content, { mode: 0o600 });
console.log("MQTT_CA_PATH cleared.");
NODE

chmod 600 .env
MQTT_CA_PATH cleared.
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ node dist/index.js > /tmp/tbls-backend-test.log 2>&1 &
APP_PID=$!

sleep 3

curl -i http://127.0.0.1:4000/api/health
[1] 111605
HTTP/1.1 200 OK
X-Powered-By: Express
Vary: Origin
Access-Control-Allow-Credentials: true
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 99
Date: Fri, 30 Oct 2026 12:35:39 GMT
X-RateLimit-Reset: 1793364340
Content-Type: application/json; charset=utf-8
Content-Length: 15
ETag: W/"f-VaSQ4oDUiZblZNAEkkN+sX+q3Sg"
Connection: keep-alive
Keep-Alive: timeout=5

{"status":"ok"}ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cat /tmp/tbls-backend-test.log
[dotenv@17.2.3] injecting env (19) from .env -- tip: 🔄 add secrets lifecycle management: https://dotenvx.com/ops
[dotenv@17.2.3] injecting env (0) from .env -- tip: 🔐 prevent building .env in docker: https://dotenvx.com/prebuild
Welcome to TBLS ☘️
Server listening on port 4000
[MQTT CONNECTED] { connected: true, returnCode: 0, username: 'tb_backend' }
[MQTT] Device listener initialized: { connected: true }
[STATUS SUBSCRIBE] Active: tb/+/status QoS: 1
PostgreSQL connected: tbls_iot
[MQTT MESSAGE RECEIVED] {
  topic: 'tb/TBLS00001/status',
  payload: '{"state": "OFF", "deviceId": "TBLS00001", "target": "led"}'
}
[MQTT MESSAGE RECEIVED] {
  topic: 'tb/TBLS00002/status',
  payload: '{"state": "ON", "deviceId": "TBLS00002", "target": "led"}'
}
[CONFIG ACK SUBSCRIBE] Active: tb/+/config/ack QoS: 1
[AVAILABILITY SUBSCRIBE] Active: tb/+/availability QoS: 1
[STATUS] Saved device state: {
  device_id: 'TBLS00001',
  target: 'led',
  state: 'OFF',
  reported_at: 2026-10-30T12:35:37.348Z
}
[STATUS] Saved device state: {
  device_id: 'TBLS00002',
  target: 'led',
  state: 'ON',
  reported_at: 2026-10-30T12:35:37.356Z
}
Health checked ✅
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ client_loop: send disconnect: Connection reset

C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Sat Oct 31 04:07:34 UTC 2026

  System load:  0.0               Temperature:           -273.1 C
  Usage of /:   50.3% of 6.61GB   Processes:             130
  Memory usage: 34%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Fri Oct 30 11:58:39 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ cd opt
-bash: cd: opt: No such file or directory
ubuntu@ip-172-31-12-247:~$ ls
Backend_deploy.zip  server.crt  tbls_iot_full.backup
ubuntu@ip-172-31-12-247:~$ dir
Backend_deploy.zip  server.crt  tbls_iot_full.backup
ubuntu@ip-172-31-12-247:~$ cd /opt/tbls-backend
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ kill "$APP_PID"
wait "$APP_PID" 2>/dev/null || true
-bash: kill: `': not a pid or valid job spec
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo ss -ltnp | grep ':4000'
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo fuser -k 4000/tcp
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo ss -ltnp | grep ':4000' || echo "Port 4000 is free"
Port 4000 is free
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo tee /etc/systemd/system/tbls-backend.service > /dev/null <<'EOF'
[Unit]
Description=TBLS IoT Backend API
After=network-online.target postgresql.service mosquitto.service
Wants=network-online.target

[Service]
Type=simple
User=ubuntu
Group=ubuntu
WorkingDirectory=/opt/tbls-backend
ExecStart=/usr/bin/node /opt/tbls-backend/dist/index.js
Restart=on-failure
RestartSec=5
Environment=NODE_ENV=production
Environment=PORT=4000
UMask=0077
NoNewPrivileges=true
PrivateTmp=true

[Install]
WantedBy=multi-user.target
EOF
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo systemctl daemon-reload
sudo systemctl enable --now tbls-backend
Created symlink '/etc/systemd/system/multi-user.target.wants/tbls-backend.service' → '/etc/systemd/system/tbls-backend.service'.
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ curl http://127.0.0.1:4000/api/health
{"status":"ok"}ubuntu@ip-172-31-12-247:/opt/tbls-backend$
ubuntu@ip-172-31-12-247:/opt/tbls-backend$
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backend

grep -n "server.listen" src/index.ts
106:server.listen(port, () => {
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backend

grep -n "server.listen" src/index.ts
106:server.listen(port, () => {
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backend

grep -n "server.listen" src/index.ts
106:server.listen(port, () => {
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ python3 - <<'PY'
from pathlib import Path

path = Path("src/index.ts")
content = path.read_text()

old = "server.listen(port, () => {"
new = 'server.listen(port, "127.0.0.1", () => {'

if content.count(old) != 1:
    raise SystemExit("Expected exactly one server.listen declaration. No changes made.")

path.write_text(content.replace(old, new))
print("Express binding updated to localhost.")
PY
Express binding updated to localhost.
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ npm run build

sudo systemctl restart tbls-backend

> server@1.0.0 build
> tsc

ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo systemctl status tbls-backend --no-pager
● tbls-backend.service - TBLS IoT Backend API
     Loaded: loaded (/etc/systemd/system/tbls-backend.service; enabled; preset: enabled)
     Active: active (running) since Sat 2026-10-31 04:16:01 UTC; 2s ago
 Invocation: 51650593fd614f53bd672b695e257621
   Main PID: 116220 (MainThread)
      Tasks: 11 (limit: 627)
     Memory: 106.2M (peak: 106.3M)
        CPU: 992ms
     CGroup: /system.slice/tbls-backend.service
             └─116220 /usr/bin/node /opt/tbls-backend/dist/index.js

Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   target: 'led',
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   state: 'ON',
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   reported_at: 2026-10-31T04:16:03.568Z
Oct 31 04:16:03 ip-172-31-12-247 node[116220]: }
Oct 31 04:16:03 ip-172-31-12-247 node[116220]: [STATUS] Saved device state: {
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   device_id: 'TBLS00001',
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   target: 'led',
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   state: 'OFF',
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   reported_at: 2026-10-31T04:16:03.568Z
Oct 31 04:16:03 ip-172-31-12-247 node[116220]: }
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo ss -ltnp | grep ':4000'
LISTEN 0      511        127.0.0.1:4000      0.0.0.0:*    users:(("MainThread",pid=116220,fd=23))
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ curl http://127.0.0.1:4000/api/health
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo apt updatesudo apt update
sudo apt install -y nginx

sudo systemctl enable --now nginx

sudo systemctl status nginx --no-pager
Hit:1 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute InRelease
Get:2 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates InRelease [137 kB]
Get:3 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-backports InRelease [137 kB]
Get:4 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates/main amd64 Components [110 kB]
Hit:5 https://deb.nodesource.com/node_24.x nodistro InRelease
Get:6 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates/universe amd64 Components [201 kB]
Get:7 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-backports/universe amd64 Components [1060 B]
Get:8 http://security.ubuntu.com/ubuntu resolute-security InRelease [137 kB]
Get:9 http://security.ubuntu.com/ubuntu resolute-security/main amd64 Components [46.7 kB]
Get:10 http://security.ubuntu.com/ubuntu resolute-security/universe amd64 Components [55.5 kB]
Fetched 826 kB in 1s (783 kB/s)
29 packages can be upgraded. Run 'apt list --upgradable' to see them.
The following package was automatically installed and is no longer required:
  pollinate
Use 'sudo apt autoremove' to remove it.

Installing:
  nginx

Installing dependencies:
  nginx-common

Suggested packages:
  fcgiwrap  nginx-doc

Summary:
  Upgrading: 0, Installing: 2, Removing: 0, Not Upgrading: 29
  Download size: 667 kB
  Space needed: 1880 kB / 3508 MB available

Get:1 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates/main amd64v3 nginx-common all 1.28.3-2ubuntu1.12 [38.2 kB]
Get:2 http://ap-south-1.ec2.archive.ubuntu.com/ubuntu resolute-updates/main amd64v3 nginx amd64 1.28.3-2ubuntu1.12 [629 kB]
Fetched 667 kB in 0s (29.6 MB/s)
Preconfiguring packages ...
Selecting previously unselected package nginx-common.
(Reading database ... 132200 files and directories currently installed.)
Preparing to unpack .../nginx-common_1.28.3-2ubuntu1.12_all.deb ...
Unpacking nginx-common (1.28.3-2ubuntu1.12) ...
Selecting previously unselected package nginx.
Preparing to unpack .../nginx_1.28.3-2ubuntu1.12_amd64v3.deb ...
Unpacking nginx (1.28.3-2ubuntu1.12) ...
Setting up nginx-common (1.28.3-2ubuntu1.12) ...
Created symlink '/etc/systemd/system/multi-user.target.wants/nginx.service' → '/usr/lib/systemd/system/nginx.service'.
Setting up nginx (1.28.3-2ubuntu1.12) ...
 * Upgrading binary nginx                                                                                                                            [ OK ]
Processing triggers for man-db (2.13.1-1build1) ...
Processing triggers for ufw (0.36.2-9build1) ...
Scanning processes...
Scanning candidates...
Scanning linux images...

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 systemctl restart networkd-dispatcher.service
 systemctl restart systemd-logind.service
 systemctl restart unattended-upgrades.service

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
Synchronizing state of nginx.service with SysV service script with /usr/lib/systemd/systemd-sysv-install.
Executing: /usr/lib/systemd/systemd-sysv-install enable nginx
● nginx.service - A high performance web server and a reverse proxy server
     Loaded: loaded (/usr/lib/systemd/system/nginx.service; enabled; preset: enabled)
     Active: active (running) since Sat 2026-10-31 04:18:22 UTC; 6s ago
 Invocation: f7fc8ee84d4240329ee938accaf1f29e
       Docs: man:nginx(8)
   Main PID: 116736 (nginx)
      Tasks: 3 (limit: 627)
     Memory: 3M (peak: 7.3M)
        CPU: 43ms
     CGroup: /system.slice/nginx.service
             ├─116736 "nginx: master process /usr/sbin/nginx -g daemon on; master_process on;"
             ├─116738 "nginx: worker process"
             └─116739 "nginx: worker process"

Oct 31 04:18:22 ip-172-31-12-247 systemd[1]: Starting nginx.service - A high performance web server and a reverse proxy server...
Oct 31 04:18:22 ip-172-31-12-247 systemd[1]: Started nginx.service - A high performance web server and a reverse proxy server.
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ client_loop: send disconnect: Connection reset

C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Sat Oct 31 04:45:41 UTC 2026

  System load:  0.0               Temperature:           -273.1 C
  Usage of /:   50.4% of 6.61GB   Processes:             137
  Memory usage: 40%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Sat Oct 31 04:07:35 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ sudo openssl x509 \
-in /etc/mosquitto/certs/server.crt \
-noout -subject -issuer -dates -ext subjectAltName
subject=CN=43.204.87.61
issuer=CN=43.204.87.61
notBefore=Oct  5 09:20:55 2026 GMT
notAfter=Oct  2 09:20:55 2036 GMT
X509v3 Subject Alternative Name:
    IP Address:43.204.87.61
ubuntu@ip-172-31-12-247:~$ timeout 10 openssl s_client \
-connect ec2-43-204-87-61.ap-south-1.compute.amazonaws.com:8883 \
-servername ec2-43-204-87-61.ap-south-1.compute.amazonaws.com \
-verify_hostname ec2-43-204-87-61.ap-south-1.compute.amazonaws.com \
-verify_return_error \
-CApath /etc/ssl/certs \
</dev/null 2>&1 | tail -15
No client certificate CA names sent
Negotiated TLS1.3 group: X25519MLKEM768
---
SSL handshake has read 2088 bytes and written 1598 bytes
Verification error: self-signed certificate
---
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
Protocol: TLSv1.3
This TLS version forbids renegotiation.
Compression: NONE
Expansion: NONE
No ALPN negotiated
Early data was not sent
Verify return code: 18 (self-signed certificate)
---
ubuntu@ip-172-31-12-247:~$ sudo systemctl status tbls-backend --no-pager
sudo systemctl status nginx --no-pager

sudo ss -ltnp | grep -E ':(80|443|4000)\b'

curl -i --max-time 5 http://127.0.0.1:4000/api/health
● tbls-backend.service - TBLS IoT Backend API
     Loaded: loaded (/etc/systemd/system/tbls-backend.service; enabled; preset: enabled)
     Active: active (running) since Sat 2026-10-31 04:16:01 UTC; 30min ago
 Invocation: 51650593fd614f53bd672b695e257621
   Main PID: 116220 (MainThread)
      Tasks: 11 (limit: 627)
     Memory: 79.3M (peak: 107.6M)
        CPU: 1.200s
     CGroup: /system.slice/tbls-backend.service
             └─116220 /usr/bin/node /opt/tbls-backend/dist/index.js

Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   state: 'ON',
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   reported_at: 2026-10-31T04:16:03.568Z
Oct 31 04:16:03 ip-172-31-12-247 node[116220]: }
Oct 31 04:16:03 ip-172-31-12-247 node[116220]: [STATUS] Saved device state: {
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   device_id: 'TBLS00001',
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   target: 'led',
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   state: 'OFF',
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   reported_at: 2026-10-31T04:16:03.568Z
Oct 31 04:16:03 ip-172-31-12-247 node[116220]: }
Oct 31 04:16:25 ip-172-31-12-247 node[116220]: Health checked ✅
● nginx.service - A high performance web server and a reverse proxy server
     Loaded: loaded (/usr/lib/systemd/system/nginx.service; enabled; preset: enabled)
     Active: active (running) since Sat 2026-10-31 04:18:22 UTC; 27min ago
 Invocation: f7fc8ee84d4240329ee938accaf1f29e
       Docs: man:nginx(8)
   Main PID: 116736 (nginx)
      Tasks: 3 (limit: 627)
     Memory: 3M (peak: 7.3M)
        CPU: 43ms
     CGroup: /system.slice/nginx.service
             ├─116736 "nginx: master process /usr/sbin/nginx -g daemon on; master_process on;"
             ├─116738 "nginx: worker process"
             └─116739 "nginx: worker process"

Oct 31 04:18:22 ip-172-31-12-247 systemd[1]: Starting nginx.service - A high performance web server and a reverse proxy server...
Oct 31 04:18:22 ip-172-31-12-247 systemd[1]: Started nginx.service - A high performance web server and a reverse proxy server.
LISTEN 0      511          0.0.0.0:80        0.0.0.0:*    users:(("nginx",pid=116739,fd=5),("nginx",pid=116738,fd=5),("nginx",pid=116736,fd=5))
LISTEN 0      511        127.0.0.1:4000      0.0.0.0:*    users:(("MainThread",pid=116220,fd=23))
LISTEN 0      511             [::]:80           [::]:*    users:(("nginx",pid=116739,fd=6),("nginx",pid=116738,fd=6),("nginx",pid=116736,fd=6))
HTTP/1.1 200 OK
X-Powered-By: Express
Vary: Origin
Access-Control-Allow-Credentials: true
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 99
Date: Sat, 31 Oct 2026 04:46:05 GMT
X-RateLimit-Reset: 1793422566
Content-Type: application/json; charset=utf-8
Content-Length: 15
ETag: W/"f-VaSQ4oDUiZblZNAEkkN+sX+q3Sg"
Connection: keep-alive
Keep-Alive: timeout=5

{"status":"ok"}ubuntu@ip-17curl -sS https://checkip.amazonaws.comp.amazonaws.com
43.204.87.61
ubuntu@ip-172-31-12-247:~$ snap version
certbot --version
snap          2.77.1
snapd         2.77.1
series        16
ubuntu        26.04
kernel        7.0.0-1014-aws
architecture  amd64
Command 'certbot' not found, but can be installed with:
sudo snap install certbot  # version 5.8.0, or
sudo apt  install certbot  # version 4.0.0-4
See 'snap info certbot' for additional versions.
ubuntu@ip-172-31-12-247:~$ sudo mkdir -p /var/www/html/.well-known/acme-challenge

sudo chown -R www-data:www-data /var/www/html
ubuntu@ip-172-31-12-247:~$ sudo tee /etc/nginx/sites-available/tbls-api > /dev/null <<'EOF'
server {
    listen 80;
    listen [::]:80;

    server_name 43.204.87.61;

    root /var/www/html;

    location ^~ /.well-known/acme-challenge/ {
        default_type text/plain;
        try_files $uri =404;
    }

    location / {
        return 200 "TBLS API certificate validation endpoint\n";
        add_header Content-Type text/plain;
    }
}
EOF
ubuntu@ip-172-31-12-247:~$ sudo ln -s /etc/nginx/sites-available/tbls-api /etc/nginx/sites-enabled/tbls-api

sudo nginx -t

sudo systemctl reload nginx
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
ubuntu@ip-172-31-12-247:~$ echo "tbls-acme-test" | sudo tee /var/www/html/.well-known/acme-challenge/test.txt
tbls-acme-test
ubuntu@ip-172-31-12-247:~$ curl http://127.0.0.1/.well-known/acme-challenge/test.txt \
-H "Host: 43.204.87.61"
tbls-acme-test
ubuntu@ip-172-31-12-247:~$ sudo snap install --classic certbot
certbot 5.9.0 from Certbot Project (certbot-eff✓) installed
ubuntu@ip-172-31-12-247:~$ sudo ln -s /snap/bin/certbot /usr/local/bin/certbot
ubuntu@ip-172-31-12-247:~$ certbot --version
certbot 5.9.0
ubuntu@ip-172-31-12-247:~$ curl.exe -i http://43.204.87.61/.well-known/acme-challenge/test.txt
curl.exe: command not found
ubuntu@ip-172-31-12-247:~$ sudo certbot certonly \
  --staging \
  --preferred-profile shortlived \
  --webroot \
  --webroot-path /var/www/html \
  --ip-address 43.204.87.61 \
  --register-unsafely-without-email \
  --agree-tos \
  --non-interactive
Saving debug log to /var/log/letsencrypt/letsencrypt.log
Account registered.
Requesting a certificate for 43.204.87.61

Certbot failed to authenticate some domains (authenticator: webroot). The Certificate Authority reported these problems:
  Identifier: 43.204.87.61
  Type:   connection
  Detail: 43.204.87.61: Fetching http://43.204.87.61/.well-known/acme-challenge/RuX1RV12tnfX1rBsTQVb26SjW8wk-i3WWlsOd1LSk7k: Timeout during connect (likely firewall problem)

Hint: The Certificate Authority failed to download the temporary challenge files created by Certbot. Ensure that the listed identifiers serve their content from the provided --webroot-path/-w and that files created there can be downloaded from the internet.

Some challenges have failed.
Ask for help or search for solutions at https://community.letsencrypt.org. See the logfile /var/log/letsencrypt/letsencrypt.log or re-run Certbot with -v for more details.
ubuntu@ip-172-31-12-247:~$ sudo ufw status verbose
Status: inactive
ubuntu@ip-172-31-12-247:~$ sudo certbot certonly \
  --staging \
  --preferred-profile shortlived \
  --webroot \
  --webroot-path /var/www/html \
  --ip-address 43.204.87.61 \
  --register-unsafely-without-email \
  --agree-tos \
  --non-interactive
Saving debug log to /var/log/letsencrypt/letsencrypt.log
Requesting a certificate for 43.204.87.61

Successfully received certificate.
Certificate is saved at: /etc/letsencrypt/live/43.204.87.61/fullchain.pem
Key is saved at:         /etc/letsencrypt/live/43.204.87.61/privkey.pem
This certificate expires on 2026-11-06.
These files will be updated when the certificate renews.
Certbot has set up a scheduled task to automatically renew this certificate in the background.
ubuntu@ip-172-31-12-247:~$ sudo certbot certonly \
  --preferred-profile shortlived \
  --webroot \
  --webroot-path /var/www/html \
  --ip-address 43.204.87.61 \
  --cert-name 43.204.87.61-prod \
  --register-unsafely-without-email \
  --agree-tos \
  --non-interactive
Saving debug log to /var/log/letsencrypt/letsencrypt.log
Account registered.
Requesting a certificate for 43.204.87.61

Successfully received certificate.
Certificate is saved at: /etc/letsencrypt/live/43.204.87.61-prod/fullchain.pem
Key is saved at:         /etc/letsencrypt/live/43.204.87.61-prod/privkey.pem
This certificate expires on 2026-11-06.
These files will be updated when the certificate renews.
Certbot has set up a scheduled task to automatically renew this certificate in the background.

- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
If you like Certbot, please consider supporting our work by:
 * Donating to ISRG / Let's Encrypt:   https://letsencrypt.org/donate
 * Donating to EFF:                    https://eff.org/donate-le
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
ubuntu@ip-172-31-12-247:~$ sudo certbot certificates
Saving debug log to /var/log/letsencrypt/letsencrypt.log

- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
Found the following certs:
  Certificate Name: 43.204.87.61-prod
    Serial Number: 61044c3ce7622f2d67f14735fef81418753
    Key Type: ECDSA
    Identifiers: 43.204.87.61
    Expiry Date: 2026-11-06 20:01:06+00:00 (VALID: 6 days)
    Certificate Path: /etc/letsencrypt/live/43.204.87.61-prod/fullchain.pem
    Private Key Path: /etc/letsencrypt/live/43.204.87.61-prod/privkey.pem
  Certificate Name: 43.204.87.61
    Serial Number: 2ce6105e27ee5035526a9234d512f1d734a1
    Key Type: ECDSA
    Identifiers: 43.204.87.61
    Expiry Date: 2026-11-06 19:59:31+00:00 (INVALID: TEST_CERT)
    Certificate Path: /etc/letsencrypt/live/43.204.87.61/fullchain.pem
    Private Key Path: /etc/letsencrypt/live/43.204.87.61/privkey.pem
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
ubuntu@ip-172-31-12-247:~$ sudo openssl x509 \
-in /etc/letsencrypt/live/43.204.87.61-prod/fullchain.pem \
-noout -subject -issuer -dates -ext subjectAltName
subject=
issuer=C=US, O=Let's Encrypt, CN=YE1
notBefore=Oct 31 04:01:07 2026 GMT
notAfter=Nov  6 20:01:06 2026 GMT
X509v3 Subject Alternative Name: critical
    IP Address:43.204.87.61
ubuntu@ip-172-31-12-247:~$ sudo tee /etc/nginx/conf.d/connection_upgrade.conf > /dev/null <<'EOF'
map $http_upgrade $connection_upgrade {
    default upgrade;
    ''      close;
}
EOF
ubuntu@ip-172-31-12-247:~$
ubuntu@ip-172-31-12-247:~$ sudo tee /etc/nginx/sites-available/tbls-api > /dev/null <<'EOF'
# HTTP: retain the ACME challenge endpoint and redirect everything else.
server {
    listen 80;
    listen [::]:80;

    server_name 43.204.87.61;

    root /var/www/html;

    location ^~ /.well-known/acme-challenge/ {
        default_type text/plain;
        try_files $uri =404;
    }

    location / {
        return 301 https://$host$request_uri;
    }
}

# HTTPS: public API reverse proxy.
server {
    listen 443 ssl;
    listen [::]:443 ssl;

    server_name 43.204.87.61;

    ssl_certificate /etc/letsencrypt/live/43.204.87.61-prod/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/43.204.87.61-prod/privkey.pem;

    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_session_cache shared:TLS:10m;
    ssl_session_timeout 1d;
    ssl_session_tickets off;

    server_tokens off;
    client_max_body_size 10m;

    # Keep HTTP-01 renewal validation available.
    location ^~ /.well-known/acme-challenge/ {
        root /var/www/html;
        default_type text/plain;
        try_files $uri =404;
    }

    # Socket.IO WebSocket and polling connections.
    location /socket.io/ {
        proxy_pass http://127.0.0.1:4000;

        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $connection_upgrade;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        proxy_read_timeout 3600s;
        proxy_send_timeout 3600s;
        proxy_buffering off;
    }

    # Express API and health endpoint.
    location / {
        proxy_pass http://127.0.0.1:4000;

        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        proxy_connect_timeout 10s;
        proxy_read_timeout 120s;
        proxy_send_timeout 120s;
    }
}
EOF
ubuntu@ip-172-31-12-247:~$ sudo rm -f /etc/nginx/sites-enabled/default
ubuntu@ip-172-31-12-247:~$ ls -l /etc/nginx/sites-enabled/
total 0
lrwxrwxrwx 1 root root 35 Oct 31 04:50 tbls-api -> /etc/nginx/sites-available/tbls-api
ubuntu@ip-172-31-12-247:~$ sudo nginx -t
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
ubuntu@ip-172-31-12-247:~$ sudo systemctl reload nginx
ubuntu@ip-172-31-12-247:~$ curl -i https://43.204.87.61/api/health
HTTP/1.1 200 OK
Server: nginx
Date: Sat, 31 Oct 2026 05:06:15 GMT
Content-Type: application/json; charset=utf-8
Content-Length: 15
Connection: keep-alive
X-Powered-By: Express
Vary: Origin
Access-Control-Allow-Credentials: true
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 99
X-RateLimit-Reset: 1793423776
ETag: W/"f-VaSQ4oDUiZblZNAEkkN+sX+q3Sg"

{"status":"ok"}ubuntu@ip-17sudo mkdir -p /etc/letsencrypt/renewal-hooks/deployal-hooks/deploy

sudo tee /etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh > /dev/null <<'EOF'
#!/bin/sh
set -eu
systemctl reload nginx
EOF

sudo chmod 755 /etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh
ubuntu@ip-172-31-12-247:~$ sudo /etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh

sudo systemctl status nginx --no-pager
● nginx.service - A high performance web server and a reverse proxy server
     Loaded: loaded (/usr/lib/systemd/system/nginx.service; enabled; preset: enabled)
     Active: active (running) since Sat 2026-10-31 04:18:22 UTC; 49min ago
 Invocation: f7fc8ee84d4240329ee938accaf1f29e
       Docs: man:nginx(8)
    Process: 118922 ExecReload=/usr/sbin/nginx -g daemon on; master_process on; -s reload (code=exited, status=0/SUCCESS)
   Main PID: 116736 (nginx)
      Tasks: 5 (limit: 627)
     Memory: 5.9M (peak: 7.3M)
        CPU: 151ms
     CGroup: /system.slice/nginx.service
             ├─116736 "nginx: master process /usr/sbin/nginx -g daemon on; master_process on;"
             ├─118860 "nginx: worker process"
             ├─118863 "nginx: worker process"
             ├─118924 "nginx: worker process"
             └─118925 "nginx: worker process"

Oct 31 04:18:22 ip-172-31-12-247 systemd[1]: Started nginx.service - A high performance web server and a reverse proxy server.
Oct 31 04:50:04 ip-172-31-12-247 systemd[1]: Reloading nginx.service - A high performance web server and a reverse proxy server...
Oct 31 04:50:04 ip-172-31-12-247 nginx[117430]: 2026/10/31 04:50:04 [notice] 117430#117430: signal process started
Oct 31 04:50:04 ip-172-31-12-247 systemd[1]: Reloaded nginx.service - A high performance web server and a reverse proxy server.
Oct 31 05:06:01 ip-172-31-12-247 systemd[1]: Reloading nginx.service - A high performance web server and a reverse proxy server...
Oct 31 05:06:01 ip-172-31-12-247 nginx[118857]: 2026/10/31 05:06:01 [notice] 118857#118857: signal process started
Oct 31 05:06:01 ip-172-31-12-247 systemd[1]: Reloaded nginx.service - A high performance web server and a reverse proxy server.
Oct 31 05:07:50 ip-172-31-12-247 systemd[1]: Reloading nginx.service - A high performance web server and a reverse proxy server...
Oct 31 05:07:50 ip-172-31-12-247 nginx[118922]: 2026/10/31 05:07:50 [notice] 118922#118922: signal process started
Oct 31 05:07:50 ip-172-31-12-247 systemd[1]: Reloaded nginx.service - A high performance web server and a reverse proxy server.
ubuntu@ip-172-31-12-247:~$ sudo systemctl list-timers --all | grep -i certbot
Sat 2026-10-31 19:55:00 UTC       14h -                                      - snap.certbot.renew.timer       snap.certbot.renew.service
ubuntu@ip-172-31-12-247:~$ sudo systemctl status snap.certbot.renew.timer --no-pager
● snap.certbot.renew.timer - Timer renew for snap application certbot.renew
     Loaded: loaded (/etc/systemd/system/snap.certbot.renew.timer; enabled; preset: enabled)
     Active: active (waiting) since Sat 2026-10-31 04:51:45 UTC; 16min ago
 Invocation: 8ddfeba359d24a60a1781649001b2f60
    Trigger: Sat 2026-10-31 19:55:00 UTC; 14h left
   Triggers: ● snap.certbot.renew.service

Oct 31 04:51:45 ip-172-31-12-247 systemd[1]: Started snap.certbot.renew.timer - Timer renew for snap application certbot.renew.
ubuntu@ip-172-31-12-247:~$ sudo certbot renew \
  --cert-name 43.204.87.61-prod \
  --dry-run
Saving debug log to /var/log/letsencrypt/letsencrypt.log

- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
Processing /etc/letsencrypt/renewal/43.204.87.61-prod.conf
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
Simulating renewal of an existing certificate for 43.204.87.61

- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
Congratulations, all simulated renewals succeeded:
  /etc/letsencrypt/live/43.204.87.61-prod/fullchain.pem (success)
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
ubuntu@ip-172-31-12-247:~$ cd /opt/tbls-backend

python3 - <<'PY'
from pathlib import Path

path = Path("src/index.ts")
content = path.read_text()

# Trust exactly one reverse proxy: Nginx.
app_line = "const app = express();"
if 'app.set("trust proxy", 1);' not in content:
    if content.count(app_line) != 1:
        raise SystemExit("Could not uniquely locate Express app initialization.")

    content = content.replace(
        app_line,
        app_line + '\napp.set("trust proxy", 1);',
        1
    )

# Allow secure, cross-site, partitioned session cookies.
old_cookie = '''    sameSite: "lax",
    maxAge: 8 * 60 * 60 * 1000,'''

new_cookie = '''    sameSite: "none",
    partitioned: true,
    maxAge: 8 * 60 * 60 * 1000,'''

if old_cookie in content:
    content = content.replace(old_cookie, new_cookie, 1)
elif new_cookie not in content:
    raise SystemExit("Could not locate session cookie configuration.")

path.write_text(content)
print("index.ts updated.")
PY
index.ts updated.
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ python3 - <<'PY'
from pathlib import Path

path = Path("src/controller/auth.ts")
content = path.read_text()

old = '''sameSite: "lax",
      path: "/",'''

new = '''sameSite: "none",
      partitioned: true,
      path: "/",'''

count = content.count(old)

if count != 2:
    raise SystemExit(
        f"Expected 2 cookie-clearing locations, found {count}. No changes made."
    )

path.write_text(content.replace(old, new))
print("Both cookie-clearing configurations updated.")
PY
Expected 2 cookie-clearing locations, found 1. No changes made.
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ grep -n -A9 -B2 'sameSite' src/index.ts
grep -n -A5 -B2 'sameSite' src/controller/auth.ts
67-    httpOnly: true,
68-    secure: process.env.NODE_ENV === "production",
69:    sameSite: "none",
70-    partitioned: true,
71-    maxAge: 8 * 60 * 60 * 1000,
72-    path: "/",
73-  },
74-});
75-
76-app.use(sessionMiddleware);
77-
78-//Initialize Socket.IO
238-    httpOnly: true,
239-    secure: process.env.NODE_ENV === "production",
240:    sameSite: "lax",
241-    path: "/",
242-  });
243-
244-  res.status(200).json({
245-    message: "Logged out successfully.",
--
293-      httpOnly: true,
294-      secure: process.env.NODE_ENV === "production",
295:      sameSite: "lax",
296-      path: "/",
297-    });
298-
299-    res.status(401).json({
300-      authenticated: false,
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ npm run build

> server@1.0.0 build
> tsc

ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo systemctl restart tbls-backend
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo systemctl status tbls-backend --no-pager

curl -i https://43.204.87.61/api/health
● tbls-backend.service - TBLS IoT Backend API
     Loaded: loaded (/etc/systemd/system/tbls-backend.service; enabled; preset: enabled)
     Active: active (running) since Sat 2026-10-31 05:13:53 UTC; 10s ago
 Invocation: 8f95a7bd621240fd84de2274cedcfc32
   Main PID: 119125 (MainThread)
      Tasks: 11 (limit: 627)
     Memory: 93.5M (peak: 93.6M)
        CPU: 1.022s
     CGroup: /system.slice/tbls-backend.service
             └─119125 /usr/bin/node /opt/tbls-backend/dist/index.js

Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   target: 'led',
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   state: 'ON',
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   reported_at: 2026-10-31T05:13:55.006Z
Oct 31 05:13:55 ip-172-31-12-247 node[119125]: }
Oct 31 05:13:55 ip-172-31-12-247 node[119125]: [STATUS] Saved device state: {
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   device_id: 'TBLS00001',
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   target: 'led',
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   state: 'OFF',
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   reported_at: 2026-10-31T05:13:55.007Z
Oct 31 05:13:55 ip-172-31-12-247 node[119125]: }
HTTP/1.1 200 OK
Server: nginx
Date: Sat, 31 Oct 2026 05:14:04 GMT
Content-Type: application/json; charset=utf-8
Content-Length: 15
Connection: keep-alive
X-Powered-By: Express
Vary: Origin
Access-Control-Allow-Credentials: true
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 99
X-RateLimit-Reset: 1793424245
ETag: W/"f-VaSQ4oDUiZblZNAEkkN+sX+q3Sg"

ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backendpt/tbls-backend

python3 - <<'PY'
from pathlib import Path
import re

path = Path("src/controller/auth.ts")
content = path.read_text()

pattern = re.compile(
    r'(?m)^([ \t]*)sameSite: "lax",\r?\n([ \t]*)path: "/",'
)

matches = list(pattern.finditer(content))

if len(matches) != 2:
    raise SystemExit(
        f"Expected 2 cookie configurations, found {len(matches)}. "
        "No changes made."
    )

def replace_cookie(match):
    indent = match.group(1)
    path_indent = match.group(2)

    return (
        f'{indent}sameSite: "none",\n'
        f'{indent}partitioned: true,\n'
        f'{path_indent}path: "/",'
    )

content = pattern.sub(replace_cookie, content)

path.write_text(content)
print("Both cookie-clearing configurations updated.")
PY
Both cookie-clearing configurations updated.
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ grep -n -A7 -B2 'sameSite' src/index.ts src/controller/auth.ts
src/index.ts-67-    httpOnly: true,
src/index.ts-68-    secure: process.env.NODE_ENV === "production",
src/index.ts:69:    sameSite: "none",
src/index.ts-70-    partitioned: true,
src/index.ts-71-    maxAge: 8 * 60 * 60 * 1000,
src/index.ts-72-    path: "/",
src/index.ts-73-  },
src/index.ts-74-});
src/index.ts-75-
src/index.ts-76-app.use(sessionMiddleware);
--
src/controller/auth.ts-238-    httpOnly: true,
src/controller/auth.ts-239-    secure: process.env.NODE_ENV === "production",
src/controller/auth.ts:240:    sameSite: "none",
src/controller/auth.ts-241-    partitioned: true,
src/controller/auth.ts-242-    path: "/",
src/controller/auth.ts-243-  });
src/controller/auth.ts-244-
src/controller/auth.ts-245-  res.status(200).json({
src/controller/auth.ts-246-    message: "Logged out successfully.",
src/controller/auth.ts-247-  });
--
src/controller/auth.ts-294-      httpOnly: true,
src/controller/auth.ts-295-      secure: process.env.NODE_ENV === "production",
src/controller/auth.ts:296:      sameSite: "none",
src/controller/auth.ts-297-      partitioned: true,
src/controller/auth.ts-298-      path: "/",
src/controller/auth.ts-299-    });
src/controller/auth.ts-300-
src/controller/auth.ts-301-    res.status(401).json({
src/controller/auth.ts-302-      authenticated: false,
src/controller/auth.ts-303-      message: "Your session is invalid or your access has been revoked.",
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ grep -n 'trust proxy' src/index.ts
27:app.set("trust proxy", 1);
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ npm run build

> server@1.0.0 build
> tsc

ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo systemctl restart tbls-backend

sudo systemctl status tbls-backend --no-pager

curl -i https://43.204.87.61/api/health
● tbls-backend.service - TBLS IoT Backend API
     Loaded: loaded (/etc/systemd/system/tbls-backend.service; enabled; preset: enabled)
     Active: active (running) since Sat 2026-10-31 05:18:21 UTC; 30ms ago
 Invocation: 9898f1cb3f704951b3ba6079b5f4cda3
   Main PID: 119262 (node)
      Tasks: 1 (limit: 627)
     Memory: 1M (peak: 2.2M)
        CPU: 16ms
     CGroup: /system.slice/tbls-backend.service
             └─119262 /usr/bin/node /opt/tbls-backend/dist/index.js

Oct 31 05:18:21 ip-172-31-12-247 systemd[1]: Started tbls-backend.service - TBLS IoT Backend API.
HTTP/1.1 502 Bad Gateway
Server: nginx
Date: Sat, 31 Oct 2026 05:18:22 GMT
Content-Type: text/html
Content-Length: 150
Connection: keep-alive

<html>
<head><title>502 Bad Gateway</title></head>
<body>
<center><h1>502 Bad Gateway</h1></center>
<hr><center>nginx</center>
</body>
</html>
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ grep -n -A15 -B5 'corsOptions\|app.use(cors\|sessionMiddleware' src/index.ts
3-import dotenv from "dotenv";
4-import { Server } from "socket.io";
5-// import connectDB from "./config/db.js";
6-import { initializeSocketIO } from "./sockets/socketHandler.js";
7-import cors from "cors";
8:import { corsOptions } from "./constant/optionObj/optionObj.js";
9-import authRoutes from "./routes/auth.route.js";
10-import { errHandlerMiddleware } from "./middleware/errHandler.middleware.js";
11-import cookieParser from "cookie-parser";
12-import socketRoutes from "./routes/socket.route.js";
13-import deviceCommandRoute from "./routes/deviceCommand.route.js";
14-import MapRoute from "./routes/map.route.js";
15-import dashboardRoutes from "./routes/dashboard.route.js";
16-import rateLimit from "express-rate-limit";
17-import session from "express-session";
18-import connectPgSimple from "connect-pg-simple";
19-import { pool, testDatabaseConnection } from "./config/db.js";
20-import { initializeDeviceMqtt } from "./controller/deviceCommand.controller.js";
21-dotenv.config();
22-
23-// Environment variable
--
35-
36-// Connect to Database
37-testDatabaseConnection();
38-
39-// Middlewares
40:app.use(cors(corsOptions));
41-app.use(express.json()); // For parsing JSON bodies
42-app.use(cookieParser(cookieSecret));
43-app.use(limiter);
44-
45-const PgSessionStore = connectPgSimple(session);
46-
47-const sessionSecret = process.env.SESSION_SECRET;
48-
49-if (!sessionSecret || sessionSecret.length < 32) {
50-  throw new Error("SESSION_SECRET must be at least 32 characters.");
51-}
52-
53:const sessionMiddleware = session({
54-  name: process.env.SESSION_COOKIE_NAME || "tbls.sid",
55-  secret: sessionSecret,
56-
57-  store: new PgSessionStore({
58-    pool,
59-    tableName: "user_sessions",
60-    createTableIfMissing: true,
61-  }),
62-
63-  resave: false,
64-  saveUninitialized: false,
65-
66-  cookie: {
67-    httpOnly: true,
68-    secure: process.env.NODE_ENV === "production",
--
71-    maxAge: 8 * 60 * 60 * 1000,
72-    path: "/",
73-  },
74-});
75-
76:app.use(sessionMiddleware);
77-
78-//Initialize Socket.IO
79-const io = new Server(server, {
80:  cors: corsOptions,
81-  transports: ["websocket", "polling"],
82-});
83-
84-// Share the same session cookie and PostgreSQL session store.
85:io.engine.use(sessionMiddleware);
86-
87-initializeSocketIO(io); // Pass the 'io' instance to the handler
88-void initializeDeviceMqtt();
89-
90-const port = Number(process.env.PORT) || 4000;
91-
92-//routes
93-app.use("/api/auth", authRoutes);
94-app.use("/api/socket", socketRoutes);
95-app.use("/api/device-command", deviceCommandRoute);
96-app.use("/api/map", MapRoute);
97-app.use("/api/dashboard", dashboardRoutes);
98-
99-// Health check endpoint for uptime monitor
100-app.get("/api/health", (req, res) => {
ubuntu@ip-172-31-12-247:/opt/tbls-backend$
ubuntu@ip-172-31-12-247:/opt/tbls-backend$
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ echo "========== BACKEND SERVICE =========="
sudo systemctl status tbls-backend --no-pager -l

echo "========== PORT 4000 =========="
sudo ss -ltnp | grep ':4000' || echo "Nothing listening on port 4000"

echo "========== BACKEND LOGS =========="
sudo journalctl -u tbls-backend -n 80 --no-pager

echo "========== WAIT AND TEST LOCAL API =========="
sleep 3
curl -i --max-time 10 http://127.0.0.1:4000/api/health

echo "========== TEST PUBLIC HTTPS API =========="
curl -i --max-time 10 https://43.204.87.61/api/health
========== BACKEND SERVICE ==========
● tbls-backend.service - TBLS IoT Backend API
     Loaded: loaded (/etc/systemd/system/tbls-backend.service; enabled; preset: enabled)
     Active: active (running) since Sat 2026-10-31 05:18:21 UTC; 3min 57s ago
 Invocation: 9898f1cb3f704951b3ba6079b5f4cda3
   Main PID: 119262 (MainThread)
      Tasks: 11 (limit: 627)
     Memory: 57.9M (peak: 81.4M)
        CPU: 1.141s
     CGroup: /system.slice/tbls-backend.service
             └─119262 /usr/bin/node /opt/tbls-backend/dist/index.js

Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   target: 'led',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   state: 'OFF',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   reported_at: 2026-10-31T05:18:23.244Z
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: }
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: [STATUS] Saved device state: {
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   device_id: 'TBLS00002',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   target: 'led',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   state: 'ON',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   reported_at: 2026-10-31T05:18:23.252Z
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: }
========== PORT 4000 ==========
LISTEN 0      511        127.0.0.1:4000      0.0.0.0:*    users:(("MainThread",pid=119262,fd=23))
========== BACKEND LOGS ==========
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   device_id: 'TBLS00001',
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   target: 'led',
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   state: 'OFF',
Oct 31 04:16:03 ip-172-31-12-247 node[116220]:   reported_at: 2026-10-31T04:16:03.568Z
Oct 31 04:16:03 ip-172-31-12-247 node[116220]: }
Oct 31 04:16:25 ip-172-31-12-247 node[116220]: Health checked ✅
Oct 31 04:46:05 ip-172-31-12-247 node[116220]: Health checked ✅
Oct 31 05:06:15 ip-172-31-12-247 node[116220]: Health checked ✅
Oct 31 05:06:30 ip-172-31-12-247 node[116220]: Health checked ✅
Oct 31 05:13:53 ip-172-31-12-247 systemd[1]: Stopping tbls-backend.service - TBLS IoT Backend API...
Oct 31 05:13:53 ip-172-31-12-247 systemd[1]: tbls-backend.service: Deactivated successfully.
Oct 31 05:13:53 ip-172-31-12-247 systemd[1]: Stopped tbls-backend.service - TBLS IoT Backend API.
Oct 31 05:13:53 ip-172-31-12-247 systemd[1]: tbls-backend.service: Consumed 1.237s CPU time over 57min 51.303s wall clock time, 107.6M memory peak.
Oct 31 05:13:53 ip-172-31-12-247 systemd[1]: Started tbls-backend.service - TBLS IoT Backend API.
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: [dotenv@17.2.3] injecting env (17) from .env -- tip: ⚙️  load multiple .env files with { path: ['.env.local', '.env'] }
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: [dotenv@17.2.3] injecting env (0) from .env -- tip: ⚙️  load multiple .env files with { path: ['.env.local', '.env'] }
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: Welcome to TBLS ☘️
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: Server listening on port 4000
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: [MQTT CONNECTED] { connected: true, returnCode: 0, username: 'tb_backend' }
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: [MQTT] Device listener initialized: { connected: true }
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: [STATUS SUBSCRIBE] Active: tb/+/status QoS: 1
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: [MQTT MESSAGE RECEIVED] {
Oct 31 05:13:54 ip-172-31-12-247 node[119125]:   topic: 'tb/TBLS00001/status',
Oct 31 05:13:54 ip-172-31-12-247 node[119125]:   payload: '{"state": "OFF", "deviceId": "TBLS00001", "target": "led"}'
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: }
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: [MQTT MESSAGE RECEIVED] {
Oct 31 05:13:54 ip-172-31-12-247 node[119125]:   topic: 'tb/TBLS00002/status',
Oct 31 05:13:54 ip-172-31-12-247 node[119125]:   payload: '{"state": "ON", "deviceId": "TBLS00002", "target": "led"}'
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: }
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: [CONFIG ACK SUBSCRIBE] Active: tb/+/config/ack QoS: 1
Oct 31 05:13:54 ip-172-31-12-247 node[119125]: [AVAILABILITY SUBSCRIBE] Active: tb/+/availability QoS: 1
Oct 31 05:13:55 ip-172-31-12-247 node[119125]: PostgreSQL connected: tbls_iot
Oct 31 05:13:55 ip-172-31-12-247 node[119125]: [STATUS] Saved device state: {
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   device_id: 'TBLS00002',
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   target: 'led',
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   state: 'ON',
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   reported_at: 2026-10-31T05:13:55.006Z
Oct 31 05:13:55 ip-172-31-12-247 node[119125]: }
Oct 31 05:13:55 ip-172-31-12-247 node[119125]: [STATUS] Saved device state: {
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   device_id: 'TBLS00001',
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   target: 'led',
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   state: 'OFF',
Oct 31 05:13:55 ip-172-31-12-247 node[119125]:   reported_at: 2026-10-31T05:13:55.007Z
Oct 31 05:13:55 ip-172-31-12-247 node[119125]: }
Oct 31 05:14:04 ip-172-31-12-247 node[119125]: Health checked ✅
Oct 31 05:18:21 ip-172-31-12-247 systemd[1]: Stopping tbls-backend.service - TBLS IoT Backend API...
Oct 31 05:18:21 ip-172-31-12-247 systemd[1]: tbls-backend.service: Deactivated successfully.
Oct 31 05:18:21 ip-172-31-12-247 systemd[1]: Stopped tbls-backend.service - TBLS IoT Backend API.
Oct 31 05:18:21 ip-172-31-12-247 systemd[1]: tbls-backend.service: Consumed 1.224s CPU time over 4min 28.679s wall clock time, 94.7M memory peak.
Oct 31 05:18:21 ip-172-31-12-247 systemd[1]: Started tbls-backend.service - TBLS IoT Backend API.
Oct 31 05:18:22 ip-172-31-12-247 node[119262]: [dotenv@17.2.3] injecting env (17) from .env -- tip: ⚙️  write to custom object with { processEnv: myObject }
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: [dotenv@17.2.3] injecting env (0) from .env -- tip: 👥 sync secrets across teammates & machines: https://dotenvx.com/ops
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: Welcome to TBLS ☘️
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: Server listening on port 4000
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: [MQTT CONNECTED] { connected: true, returnCode: 0, username: 'tb_backend' }
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: [MQTT] Device listener initialized: { connected: true }
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: [STATUS SUBSCRIBE] Active: tb/+/status QoS: 1
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: PostgreSQL connected: tbls_iot
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: [MQTT MESSAGE RECEIVED] {
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   topic: 'tb/TBLS00001/status',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   payload: '{"state": "OFF", "deviceId": "TBLS00001", "target": "led"}'
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: }
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: [MQTT MESSAGE RECEIVED] {
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   topic: 'tb/TBLS00002/status',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   payload: '{"state": "ON", "deviceId": "TBLS00002", "target": "led"}'
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: }
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: [CONFIG ACK SUBSCRIBE] Active: tb/+/config/ack QoS: 1
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: [AVAILABILITY SUBSCRIBE] Active: tb/+/availability QoS: 1
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: [STATUS] Saved device state: {
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   device_id: 'TBLS00001',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   target: 'led',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   state: 'OFF',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   reported_at: 2026-10-31T05:18:23.244Z
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: }
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: [STATUS] Saved device state: {
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   device_id: 'TBLS00002',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   target: 'led',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   state: 'ON',
Oct 31 05:18:23 ip-172-31-12-247 node[119262]:   reported_at: 2026-10-31T05:18:23.252Z
Oct 31 05:18:23 ip-172-31-12-247 node[119262]: }
========== WAIT AND TEST LOCAL API ==========
HTTP/1.1 200 OK
X-Powered-By: Express
Vary: Origin
Access-Control-Allow-Credentials: true
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 99
Date: Sat, 31 Oct 2026 05:22:22 GMT
X-RateLimit-Reset: 1793424743
Content-Type: application/json; charset=utf-8
Content-Length: 15
ETag: W/"f-VaSQ4oDUiZblZNAEkkN+sX+q3Sg"
Connection: keep-alive
Keep-Alive: timeout=5

{"status":"ok"}========== TEST PUBLIC HTTPS API ==========
HTTP/1.1 200 OK
Server: nginx
Date: Sat, 31 Oct 2026 05:22:22 GMT
Content-Type: application/json; charset=utf-8
Content-Length: 15
Connection: keep-alive
X-Powered-By: Express
Vary: Origin
Access-Control-Allow-Credentials: true
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 99
X-RateLimit-Reset: 1793424743
ETag: W/"f-VaSQ4oDUiZblZNAEkkN+sX+q3Sg"

ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backendpt/tbls-backend

cat src/constant/optionObj/optionObj.ts
import { type CorsOptions } from "cors";
import dotenv from "dotenv";
import { type CookieOptions } from "express";
dotenv.config();
const frontendUrl = process.env.FRONTEND_URL || "https://airclip.netlify.app";
const frontendUrlForDevelopment =
  process.env.FRONTEND_URL_FOR_DEVELOPMENT || "";

export const corsOptions: CorsOptions = {
  credentials: true,
  origin: [frontendUrl, frontendUrlForDevelopment,"http://192.168.43.139:5173","https://tbls-ten.vercel.app","https://emit-tumble-trimness.ngrok-free.dev"],
  methods: ["GET", "POST", "PUT", "DELETE"],
  allowedHeaders: ["Content-Type", "Authorization", "X-Requested-With"],
};

export const socketIoOptions = {
  origin:[ frontendUrl, "http://192.168.43.139:5173"],
  methods: ["GET", "POST"],
  credentials: true,
};

export const expressSessionOptions = {
  secret: process.env.EXPRESS_SESSION_SECRET || "",
  resave: false,
  saveUninitialized: true,
  cookie: {
    maxAge: 2 * 60 * 1000,
  },
};

export const createCookieOptions: CookieOptions = {
  httpOnly: true,
  secure: true,
  expires: new Date(Date.now() + 30 * 24 * 60 * 60 * 1000), // 30 days
  signed: true,
  sameSite: "none" as "none",
};

export const createCookieOptionsForAdmin: CookieOptions = {
  httpOnly: true,
  secure: true,
  expires: new Date(Date.now() + 1 * 24 * 60 * 60 * 1000), // 1 days
  signed: true,
  sameSite: "none" as "none",
};
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sed -n '45,90p' src/index.ts
const PgSessionStore = connectPgSimple(session);

const sessionSecret = process.env.SESSION_SECRET;

if (!sessionSecret || sessionSecret.length < 32) {
  throw new Error("SESSION_SECRET must be at least 32 characters.");
}

const sessionMiddleware = session({
  name: process.env.SESSION_COOKIE_NAME || "tbls.sid",
  secret: sessionSecret,

  store: new PgSessionStore({
    pool,
    tableName: "user_sessions",
    createTableIfMissing: true,
  }),

  resave: false,
  saveUninitialized: false,

  cookie: {
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "none",
    partitioned: true,
    maxAge: 8 * 60 * 60 * 1000,
    path: "/",
  },
});

app.use(sessionMiddleware);

//Initialize Socket.IO
const io = new Server(server, {
  cors: corsOptions,
  transports: ["websocket", "polling"],
});

// Share the same session cookie and PostgreSQL session store.
io.engine.use(sessionMiddleware);

initializeSocketIO(io); // Pass the 'io' instance to the handler
void initializeDeviceMqtt();

const port = Number(process.env.PORT) || 4000;
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sed -n '225,305p' src/controller/auth.ts
// 4. Logout
export const logout = async (req: Rq, res: Rs) => {
  await new Promise<void>((resolve, reject) => {
    req.session.destroy((error) => {
      if (error) {
        reject(error);
      } else {
        resolve();
      }
    });
  });

  res.clearCookie(process.env.SESSION_COOKIE_NAME || "tbls.sid", {
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "none",
    partitioned: true,
    path: "/",
  });

  res.status(200).json({
    message: "Logged out successfully.",
  });
};

export const checkToken = async (req: Rq, res: Rs) => {
  const userId = req.session.userId;

  if (!userId) {
    res.status(401).json({
      authenticated: false,
      message: "Authentication required.",
    });
    return;
  }

  const result = await pool.query(
    `
      SELECT
        id::text AS id,
        email,
        name,
        mobile,
        designation,
        division,
        allow_access AS "allowAccess",
        is_admin AS "isAdmin",
        user_allocation_limit AS "userAllocationLimit",
        permissions,
        device_can_access,
        selected_device
      FROM public.users
      WHERE id = $1
      LIMIT 1
    `,
    [userId],
  );

  const user = result.rows[0];

  if (!user || !user.allowAccess) {
    await new Promise<void>((resolve, reject) => {
      req.session.destroy((error) => {
        if (error) reject(error);
        else resolve();
      });
    });

    res.clearCookie(process.env.SESSION_COOKIE_NAME || "tbls.sid", {
      httpOnly: true,
      secure: process.env.NODE_ENV === "production",
      sameSite: "none",
      partitioned: true,
      path: "/",
    });

    res.status(401).json({
      authenticated: false,
      message: "Your session is invalid or your access has been revoked.",
    });
    return;
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ grep -n "trust proxy" src/index.ts
27:app.set("trust proxy", 1);
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ curl -i \
  -H "Origin: https://tblsmonitor.amplify.app" \
  https://43.204.87.61/api/health
HTTP/1.1 200 OK
Server: nginx
Date: Sat, 31 Oct 2026 05:24:32 GMT
Content-Type: application/json; charset=utf-8
Content-Length: 15
Connection: keep-alive
X-Powered-By: Express
Access-Control-Allow-Origin: https://tblsmonitor.amplify.app
Vary: Origin
Access-Control-Allow-Credentials: true
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 98
X-RateLimit-Reset: 1793424743
ETag: W/"f-VaSQ4oDUiZblZNAEkkN+sX+q3Sg"

{"status":"ok"}ubuntu@ip-172-31-12-247:/opt/tbls-backend$
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ cd /opt/tbls-backend

cp src/constant/optionObj/optionObj.ts \
src/constant/optionObj/optionObj.ts.backup

cat > src/constant/optionObj/optionObj.ts <<'EOF'
import { type CorsOptions } from "cors";
import dotenv from "dotenv";
import { type CookieOptions } from "express";

dotenv.config();

const frontendUrl = process.env.FRONTEND_URL;
const frontendUrlForDevelopment =
  process.env.FRONTEND_URL_FOR_DEVELOPMENT;

if (!frontendUrl) {
  throw new Error("FRONTEND_URL is required.");
}

const allowedOrigins = [
  frontendUrl,
  ...(frontendUrlForDevelopment
    ? [frontendUrlForDevelopment]
    : []),
];

const allowedMethods = [
  "GET",
  "HEAD",
  "POST",
  "PUT",
  "PATCH",
  "DELETE",
];

export const corsOptions: CorsOptions = {
  credentials: true,
  origin: allowedOrigins,
  methods: allowedMethods,
  allowedHeaders: [
    "Content-Type",
    "Authorization",
    "X-Requested-With",
  ],
};

export const socketIoOptions = {
  origin: allowedOrigins,
  methods: allowedMethods,
  credentials: true,
};

export const expressSessionOptions = {
  secret: process.env.EXPRESS_SESSION_SECRET || "",
  resave: false,
  saveUninitialized: true,
  cookie: {
    maxAge: 2 * 60 * 1000,
  },
};

export const createCookieOptions: CookieOptions = {
  httpOnly: true,
  secure: true,
  partitioned: true,
  expires: new Date(Date.now() + 30 * 24 * 60 * 60 * 1000),
  signed: true,
  sameSite: "none",
};

export const createCookieOptionsForAdmin: CookieOptions = {
  httpOnly: true,
  secure: true,
  partitioned: true,
  expires: new Date(Date.now() + 1 * 24 * 60 * 60 * 1000),
  signed: true,
  sameSite: "none",
};
EOF
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ npm run build

> server@1.0.0 build
> tsc

ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo systemctl restart tbls-backend
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sleep 3

sudo systemctl status tbls-backend --no-pager

curl -i https://43.204.87.61/api/health
● tbls-backend.service - TBLS IoT Backend API
     Loaded: loaded (/etc/systemd/system/tbls-backend.service; enabled; preset: enabled)
     Active: active (running) since Sat 2026-10-31 05:27:02 UTC; 8s ago
 Invocation: af92e7df33414e609500d0132bc6707f
   Main PID: 119541 (MainThread)
      Tasks: 11 (limit: 627)
     Memory: 80.6M (peak: 81M)
        CPU: 970ms
     CGroup: /system.slice/tbls-backend.service
             └─119541 /usr/bin/node /opt/tbls-backend/dist/index.js

Oct 31 05:27:03 ip-172-31-12-247 node[119541]:   target: 'led',
Oct 31 05:27:03 ip-172-31-12-247 node[119541]:   state: 'ON',
Oct 31 05:27:03 ip-172-31-12-247 node[119541]:   reported_at: 2026-10-31T05:27:03.196Z
Oct 31 05:27:03 ip-172-31-12-247 node[119541]: }
Oct 31 05:27:03 ip-172-31-12-247 node[119541]: [STATUS] Saved device state: {
Oct 31 05:27:03 ip-172-31-12-247 node[119541]:   device_id: 'TBLS00001',
Oct 31 05:27:03 ip-172-31-12-247 node[119541]:   target: 'led',
Oct 31 05:27:03 ip-172-31-12-247 node[119541]:   state: 'OFF',
Oct 31 05:27:03 ip-172-31-12-247 node[119541]:   reported_at: 2026-10-31T05:27:03.196Z
Oct 31 05:27:03 ip-172-31-12-247 node[119541]: }
HTTP/1.1 200 OK
Server: nginx
Date: Sat, 31 Oct 2026 05:27:10 GMT
Content-Type: application/json; charset=utf-8
Content-Length: 15
Connection: keep-alive
X-Powered-By: Express
Vary: Origin
Access-Control-Allow-Credentials: true
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 99
X-RateLimit-Reset: 1793425031
ETag: W/"f-VaSQ4oDUiZblZNAEkkN+sX+q3Sg"

{"status":"ok"}ubuntu@ip-172-31-12-247:/optcurl -i -X OPTIONS \-i -X OPTIONS \
  https://43.204.87.61/api/auth/login \
  -H "Origin: https://tblsmonitor.amplify.app" \
  -H "Access-Control-Request-Method: POST" \
  -H "Access-Control-Request-Headers: content-type"
HTTP/1.1 204 No Content
Server: nginx
Date: Sat, 31 Oct 2026 05:27:18 GMT
Content-Length: 0
Connection: keep-alive
X-Powered-By: Express
Access-Control-Allow-Origin: https://tblsmonitor.amplify.app
Vary: Origin
Access-Control-Allow-Credentials: true
Access-Control-Allow-Methods: GET,HEAD,POST,PUT,PATCH,DELETE
Access-Control-Allow-Headers: Content-Type,Authorization,X-Requested-With

ubuntu@ip-172-31-12-247:/opt/tbls-backend$ client_loop: send disconnect: Connection reset

C:\Users\knikk\Downloads\aws>ssh -i .\mqtt-server-key.pem ubuntu@43.204.87.61
Welcome to Ubuntu 26.04.1 LTS (GNU/Linux 7.0.0-1014-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Sat Oct 31 06:36:48 UTC 2026

  System load:  0.0               Temperature:           -273.1 C
  Usage of /:   52.4% of 6.61GB   Processes:             138
  Memory usage: 40%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.12.247

 * Ubuntu Pro delivers the most comprehensive open source security and
   compliance features.

   https://ubuntu.com/aws/pro

Expanded Security Maintenance for Applications is not enabled.

34 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

1 additional security update can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


Last login: Sat Oct 31 04:45:42 2026 from 49.43.160.138
ubuntu@ip-172-31-12-247:~$ cd /opt/tbls-backend

nano .env
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ sudo systemctl restart tbls-backend

sleep 3

sudo systemctl status tbls-backend --no-pager
● tbls-backend.service - TBLS IoT Backend API
     Loaded: loaded (/etc/systemd/system/tbls-backend.service; enabled; preset: enabled)
     Active: active (running) since Sat 2026-10-31 06:37:24 UTC; 3s ago
 Invocation: 98c56ca72d084f5696f31d3a08745f55
   Main PID: 120164 (MainThread)
      Tasks: 11 (limit: 627)
     Memory: 74M (peak: 74.1M)
        CPU: 915ms
     CGroup: /system.slice/tbls-backend.service
             └─120164 /usr/bin/node /opt/tbls-backend/dist/index.js

Oct 31 06:37:25 ip-172-31-12-247 node[120164]:   target: 'led',
Oct 31 06:37:25 ip-172-31-12-247 node[120164]:   state: 'ON',
Oct 31 06:37:25 ip-172-31-12-247 node[120164]:   reported_at: 2026-10-31T06:37:25.437Z
Oct 31 06:37:25 ip-172-31-12-247 node[120164]: }
Oct 31 06:37:25 ip-172-31-12-247 node[120164]: [STATUS] Saved device state: {
Oct 31 06:37:25 ip-172-31-12-247 node[120164]:   device_id: 'TBLS00001',
Oct 31 06:37:25 ip-172-31-12-247 node[120164]:   target: 'led',
Oct 31 06:37:25 ip-172-31-12-247 node[120164]:   state: 'OFF',
Oct 31 06:37:25 ip-172-31-12-247 node[120164]:   reported_at: 2026-10-31T06:37:25.442Z
Oct 31 06:37:25 ip-172-31-12-247 node[120164]: }
ubuntu@ip-172-31-12-247:/opt/tbls-backend$ curl -i \
  -H "Origin: https://vansh.d30bulb2jhiy37.amplifyapp.com" \
  https://43.204.87.61/api/health
HTTP/1.1 200 OK
Server: nginx
Date: Sat, 31 Oct 2026 06:37:33 GMT
Content-Type: application/json; charset=utf-8
Content-Length: 15
Connection: keep-alive
X-Powered-By: Express
Access-Control-Allow-Origin: https://vansh.d30bulb2jhiy37.amplifyapp.com
Vary: Origin
Access-Control-Allow-Credentials: true
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 99
X-RateLimit-Reset: 1793429254
ETag: W/"f-VaSQ4oDUiZblZNAEkkN+sX+q3Sg"

{"status":"ok"}ubuntu@ip-172-31-12-247:/opt/tbls-backend$