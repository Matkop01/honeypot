import random

processes = [
    {"PID": "    1", "TTY": "?",     "TIME": "00:00:03", "CMD": "init"},
    {"PID": "  500", "TTY": "?",     "TIME": "00:00:02", "CMD": "systemd"},
    {"PID": "  678", "TTY": "?",     "TIME": "00:00:00", "CMD": "sshd"},
    {"PID": " 1024", "TTY": "?",     "TIME": "00:01:34", "CMD": "cron"},
    {"PID": " 1345", "TTY": "?",     "TIME": "00:00:10", "CMD": "dbus-daemon"},
    {"PID": " 2056", "TTY": "?",     "TIME": "00:00:15", "CMD": "udevd"},
    {"PID": " 3092", "TTY": "?",     "TIME": "00:00:02", "CMD": "rsyslogd"},
    {"PID": " 4123", "TTY": "?",     "TIME": "00:00:03", "CMD": "polkitd"},
    {"PID": " 5230", "TTY": "?",     "TIME": "00:00:08", "CMD": "NetworkManager"},
    {"PID": " 6342", "TTY": "?",     "TIME": "00:00:12", "CMD": "cupsd"},
    {"PID": " 7355", "TTY": "?",     "TIME": "00:00:05", "CMD": "gdm"},
    {"PID": " 8467", "TTY": "?",     "TIME": "00:00:01", "CMD": "avahi-daemon"},
    {"PID": " 9510", "TTY": "?",     "TIME": "00:00:03", "CMD": "smartd"},
    {"PID": "10512", "TTY": "?",     "TIME": "00:00:02", "CMD": "bluetoothd"},
    {"PID": "11678", "TTY": "?",     "TIME": "00:00:06", "CMD": "apache2"},
    {"PID": "11745", "TTY": "?",     "TIME": "00:00:07", "CMD": "mysqld"},
    {"PID": "12894", "TTY": "?",     "TIME": "00:00:01", "CMD": "nfsd"},
    {"PID": "12956", "TTY": "?",     "TIME": "00:00:04", "CMD": "rpcbind"},
    {"PID": "14023", "TTY": "?",     "TIME": "00:00:00", "CMD": "vsftpd"},
    {"PID": "15012", "TTY": "?",     "TIME": "00:00:00", "CMD": "lxd"},
    {"PID": "16018", "TTY": "?",     "TIME": "00:00:09", "CMD": "snapd"},
    {"PID": "17001", "TTY": "?",     "TIME": "00:00:07", "CMD": "journald"},
    {"PID": "18011", "TTY": "?",     "TIME": "00:00:02", "CMD": "irqbalance"},
    {"PID": "19045", "TTY": "?",     "TIME": "00:00:03", "CMD": "atd"},
    {"PID": "20090", "TTY": "?",     "TIME": "00:00:00", "CMD": "ntpd"},
    {"PID": "21012", "TTY": "?",     "TIME": "00:00:02", "CMD": "rsync"},
    {"PID": "22013", "TTY": "?",     "TIME": "00:00:01", "CMD": "fail2ban-server"},
    {"PID": "23067", "TTY": "?",     "TIME": "00:00:04", "CMD": "haproxy"},
    {"PID": "24056", "TTY": "?",     "TIME": "00:00:06", "CMD": "php-fpm"},
    {"PID": "25088", "TTY": "?",     "TIME": "00:00:03", "CMD": "dockerd"},
    {"PID": "26009", "TTY": "?",     "TIME": "00:00:08", "CMD": "containerd"},
    {"PID": "27014", "TTY": "?",     "TIME": "00:00:01", "CMD": "firewalld"},
    {"PID": "28090", "TTY": "?",     "TIME": "00:00:02", "CMD": "postgresql"},
    {"PID": "29023", "TTY": "?",     "TIME": "00:00:03", "CMD": "redis-server"},
    {"PID": "30012", "TTY": "?",     "TIME": "00:00:01", "CMD": "memcached"},
    {"PID": "31045", "TTY": "?",     "TIME": "00:00:00", "CMD": "mdadm"},
    {"PID": "32067", "TTY": "?",     "TIME": "00:00:03", "CMD": "squid"},
    {"PID": "33078", "TTY": "?",     "TIME": "00:00:01", "CMD": "lighttpd"},
    {"PID": "34099", "TTY": "?",     "TIME": "00:00:05", "CMD": "openvpn"},
    {"PID": "35010", "TTY": "?",     "TIME": "00:00:01", "CMD": "dhclient"},
    {"PID": "36023", "TTY": "?",     "TIME": "00:00:02", "CMD": "xinetd"},
    {"PID": "37045", "TTY": "?",     "TIME": "00:00:04", "CMD": "samba"},
    {"PID": "38056", "TTY": "?",     "TIME": "00:00:03", "CMD": "zabbix_agentd"},
    {"PID": "39089", "TTY": "?",     "TIME": "00:00:01", "CMD": "monit"},
    {"PID": "40012", "TTY": "?",     "TIME": "00:00:03", "CMD": "rsyncd"},
    {"PID": "41034", "TTY": "?",     "TIME": "00:00:02", "CMD": "ssh-agent"},
    {"PID": "42056", "TTY": "?",     "TIME": "00:00:04", "CMD": "nginx"},
    {"PID": "43067", "TTY": "?",     "TIME": "00:00:05", "CMD": "dovecot"},
    {"PID": "44078", "TTY": "?",     "TIME": "00:00:03", "CMD": "slapd"},
    {"PID": "45089", "TTY": "?",     "TIME": "00:00:02", "CMD": "postfix"},
    {"PID": "46099", "TTY": "?",     "TIME": "00:00:02", "CMD": "cups-browsed"}
]
usedProcesses=[]

def generate_random_time():
    hours = random.randint(0, 0)
    minutes = random.randint(0, 25)
    seconds = random.randint(0, 59)
    return f"{hours:02}:{minutes:02}:{seconds:02}"

def checkEmptyProcesses():
    if len(processes) == 0:
        for process in usedProcesses:
            processes.append(process)
            usedProcesses.remove(process)
def generateRandomProcesses():
    checkEmptyProcesses()
    process = random.choice(processes)
    usedProcesses.append(process)
    processes.remove(process)

    a = f"{process['PID']} {process['TTY']}        {generate_random_time()}  {process['CMD']}"
    return a
