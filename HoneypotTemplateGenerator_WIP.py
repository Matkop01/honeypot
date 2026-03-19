import os
import random
import json
from collections import defaultdict


class LinuxTemplateLearner:
    def __init__(self):
        self.file_patterns = defaultdict(list)
        self.base_dirs = set()

    def learn_from_filesystem(self, root_path="/"):

        for dirpath, dirnames, filenames in os.walk(root_path):

            self.base_dirs.add(dirpath)

            for file in filenames:
                extension = os.path.splitext(file)[1]
                self.file_patterns[dirpath].append(extension if extension else "no_extension")

    def learn_from_template(self, template):

        for path in template:
            dirpath, filename = os.path.split(path)
            self.base_dirs.add(dirpath)

            if filename:
                extension = os.path.splitext(filename)[1]
                self.file_patterns[dirpath].append(extension if extension else "no_extension")

    def generate_template(self, count=50):

        template = []

        for base_dir, extensions in self.file_patterns.items():
            for _ in range(random.randint(1, 5)):
                if extensions:
                    extension = random.choice(extensions)
                    random_file = f"{base_dir}{extension if extension != 'no_extension' else ''}"
                    template.append(f"{base_dir}/{random_file}")
                else:
                    template.append(f"{base_dir}/{base_dir}{random.randint(1, 100)}")

        for _ in range(count):
            random_base = random.choice(list(self.base_dirs))
            random_file = f"{random_base}.txt"
            template.append(f"{random_base}/{random_file}")

        return template

    def save_memory(self, file_path="memory.json"):
        memory = {
            "base_dirs": list(self.base_dirs),
            "file_patterns": {key: value for key, value in self.file_patterns.items()}
        }
        with open(file_path, "w") as file:
            json.dump(memory, file, indent=4)

    def load_memory(self, file_path="memory.json"):

        if not os.path.exists(file_path):
            print(f"No memory file found at {file_path}. Starting fresh.")
            return

        with open(file_path, "r") as file:
            memory = json.load(file)
            self.base_dirs = set(memory["base_dirs"])
            self.file_patterns = defaultdict(list, memory["file_patterns"])


if __name__ == "__main__":
    learner = LinuxTemplateLearner()

    learner.load_memory()

    example_template = [
        "/bin/bash",
        "/bin/cat",
        "/bin/chmod",
        "/bin/cp",
        "/bin/ls",
        "/bin/mkdir",
        "/bin/mv",
        "/bin/rm",
        "/bin/sh",
        "/bin/touch",
        "/boot/grub/grub.cfg",
        "/boot/grub/i386-pc/",
        "/boot/grub/themes/",
        "/boot/vmlinuz",
        "/dev/null",
        "/dev/random",
        "/dev/sda",
        "/dev/sda1",
        "/dev/tty",
        "/dev/zero",
        "/etc/passwd",
        "/etc/shadow",
        "/etc/group",
        "/etc/hosts",
        "/etc/hostname",
        "/etc/ssh/sshd_config",
        "/etc/ssh/ssh_host_rsa_key",
        "/etc/network/interfaces",
        "/etc/network/resolv.conf",
        "/home/user/Documents/file.txt",
        "/home/user/Downloads/",
        "/home/user/Pictures/",
        "/home/user/Music/",
        "/home/user/Videos/",
        "/home/user/.bashrc",
        "/home/root/.bash_history",
        "/home/root/.ssh/",
        "/home/root/.ssh/authorized_keys",
        "/home/root/README",
        "/lib/x86_64-linux-gnu/libc.so.6",
        "/lib/x86_64-linux-gnu/libdl.so.2",
        "/lib/x86_64-linux-gnu/libm.so.6",
        "/lib/modules/kernel/net/",
        "/opt/app/config.yaml",
        "/opt/app/data/",
        "/opt/some_other_app/",
        "/proc/1/cmdline",
        "/proc/1/environ",
        "/proc/1/status",
        "/proc/self/exe",
        "/proc/self/fd/",
        "/root/.bashrc",
        "/root/.profile",
        "/root/.ssh/id_rsa",
        "/sbin/fsck",
        "/sbin/init",
        "/sbin/mount",
        "/sbin/reboot",
        "/tmp/temp1",
        "/tmp/temp2",
        "/usr/bin/nano",
        "/usr/bin/vim",
        "/usr/bin/python3",
        "/usr/lib/python3.9/",
        "/usr/lib/modules/",
        "/usr/local/bin/",
        "/usr/local/etc/",
        "/usr/local/share/",
        "/usr/share/doc/",
        "/usr/share/man/man1/",
        "/usr/share/man/man5/",
        "/usr/share/locale/",
        "/var/log/auth.log",
        "/var/log/syslog",
        "/var/log/dmesg",
        "/var/run/utmp",
        "/var/tmp/"
    ]
    general_server_template = [
        "/bin/bash",
        "/bin/grep",
        "/bin/sed",
        "/bin/tar",
        "/boot/grub/grub.cfg",
        "/boot/vmlinuz-linux",
        "/boot/initrd.img",
        "/dev/null",
        "/dev/random",
        "/dev/sda",
        "/dev/sda1",
        "/dev/sdb1",
        "/dev/tty",
        "/etc/fstab",
        "/etc/passwd",
        "/etc/shadow",
        "/etc/group",
        "/etc/hostname",
        "/etc/hosts",
        "/etc/network/interfaces",
        "/etc/apt/sources.list",
        "/etc/ssh/sshd_config",
        "/etc/systemd/system/default.target",
        "/etc/systemd/system/multi-user.target",
        "/lib/modules/5.10.0/kernel/net/ipv4/ipv4.ko",
        "/lib/modules/5.10.0/kernel/fs/ext4/ext4.ko",
        "/proc/1/cmdline",
        "/proc/1/status",
        "/proc/sys/net/ipv4/ip_forward",
        "/root/.bashrc",
        "/root/.ssh/id_rsa",
        "/sbin/fsck",
        "/sbin/reboot",
        "/tmp/install.log",
        "/tmp/session-1.sock",
        "/usr/bin/vim",
        "/usr/bin/python3",
        "/usr/lib/python3.9/os.py",
        "/usr/lib/modules/5.10.0/",
        "/usr/local/bin/custom_app",
        "/usr/local/etc/custom_config.conf",
        "/usr/share/doc/README",
        "/usr/share/man/man1/bash.1.gz",
        "/var/log/auth.log",
        "/var/log/syslog",
        "/var/log/dmesg",
        "/var/run/utmp",
        "/var/tmp/cache_file.tmp"
    ]
    web_server_template = [
        "/etc/apache2/apache2.conf",
        "/etc/apache2/sites-available/000-default.conf",
        "/etc/apache2/sites-available/example.com.conf",
        "/etc/apache2/sites-enabled/000-default.conf",
        "/etc/apache2/sites-enabled/example.com.conf",
        "/etc/letsencrypt/live/example.com/fullchain.pem",
        "/etc/letsencrypt/live/example.com/privkey.pem",
        "/var/www/html/index.html",
        "/var/www/html/assets/css/styles.css",
        "/var/www/html/assets/js/scripts.js",
        "/var/www/html/uploads/image1.jpg",
        "/var/www/html/uploads/image2.png",
        "/var/log/apache2/access.log",
        "/var/log/apache2/error.log",
        "/var/log/letsencrypt/letsencrypt.log",
        "/usr/bin/curl",
        "/usr/bin/wget",
        "/usr/lib/apache2/modules/mod_ssl.so",
        "/usr/lib/apache2/modules/mod_rewrite.so",
        "/var/cache/apache2/mod_cache_disk/cache.db"
    ]
    docker_server_template = [
        "/etc/docker/daemon.json",
        "/etc/systemd/system/docker.service",
        "/etc/systemd/system/docker.socket",
        "/var/lib/docker/containers/1234abcd1234abcd1234abcd1234abcd/config.v2.json",
        "/var/lib/docker/containers/1234abcd1234abcd1234abcd1234abcd/hostconfig.json",
        "/var/lib/docker/overlay2/abcd1234abcd1234abcd1234abcd1234/diff/etc/app/config.yaml",
        "/var/lib/docker/overlay2/abcd1234abcd1234abcd1234abcd1234/merged/etc/app/config.yaml",
        "/usr/bin/docker",
        "/usr/bin/containerd",
        "/usr/bin/runc",
        "/usr/local/bin/docker-compose"
    ]
    log_server_template = [
        "/var/log/auth.log",
        "/var/log/syslog",
        "/var/log/dmesg",
        "/var/log/journal/system.journal",
        "/var/log/kern.log",
        "/var/log/dpkg.log",
        "/var/log/cron.log",
        "/var/log/nginx/access.log",
        "/var/log/nginx/error.log",
        "/var/log/mysql/error.log",
        "/var/log/mysql/slow.log",
        "/var/log/secure",
        "/var/log/audit/audit.log",
        "/var/log/xorg.0.log"
    ]
    kubernetes_server_template = [
        "/etc/kubernetes/admin.conf",
        "/etc/kubernetes/manifests/kube-apiserver.yaml",
        "/etc/kubernetes/manifests/kube-scheduler.yaml",
        "/etc/kubernetes/manifests/kube-controller-manager.yaml",
        "/etc/kubernetes/pki/ca.crt",
        "/etc/kubernetes/pki/apiserver.crt",
        "/etc/kubernetes/pki/apiserver.key",
        "/var/lib/kubelet/config.yaml",
        "/var/lib/kubelet/pods/1234abcd-1234-abcd-1234-123456abcdef/volumes/kubernetes.io~empty-dir/tmp-volume",
        "/var/lib/kubelet/pods/5678efgh-5678-efgh-5678-56789abcdef/volumes/kubernetes.io~configmap/config-volume",
        "/usr/local/bin/kubectl",
        "/usr/local/bin/kubelet",
        "/usr/local/bin/kubeadm"
    ]
    dev_server_template = [
        "/home/devuser/.bashrc",
        "/home/devuser/.vimrc",
        "/home/devuser/.ssh/config",
        "/home/devuser/Projects/project1/main.py",
        "/home/devuser/Projects/project1/utils/helpers.py",
        "/home/devuser/Projects/project1/data/input.csv",
        "/home/devuser/Projects/project1/output/results.json",
        "/home/devuser/Projects/project2/app.js",
        "/home/devuser/Projects/project2/package.json",
        "/home/devuser/Projects/project2/node_modules/express/index.js",
        "/usr/local/bin/code",
        "/usr/local/bin/node",
        "/usr/local/bin/npm",
        "/var/log/git/git.log",
        "/var/log/git/error.log",
        "/tmp/git_temp_1234.log"
    ]
    debian_dns_server_template = [
        "/etc/bind/named.conf",
        "/etc/bind/named.conf.options",
        "/etc/bind/named.conf.local",
        "/etc/bind/named.conf.default-zones",
        "/var/cache/bind/",
        "/var/log/bind9/query.log",
        "/var/log/bind9/named.log",
        "/etc/resolv.conf",
        "/usr/sbin/named",
        "/usr/bin/dig",
        "/usr/bin/nslookup"
    ]
    debian_backup_server_template = [
        "/etc/rsyncd.conf",
        "/etc/rsnapshot.conf",
        "/etc/backuppc/config.pl",
        "/var/lib/backuppc/",
        "/var/log/rsyncd.log",
        "/var/log/rsnapshot.log",
        "/var/log/backuppc/pc/host1/backup.log",
        "/var/log/backuppc/pc/host2/backup.log",
        "/usr/bin/rsync",
        "/usr/bin/rsnapshot",
        "/usr/share/backuppc/bin/BackupPC_serverMesg",
        "/usr/share/backuppc/bin/BackupPC_dump",
        "/etc/systemd/system/rsync.service",
        "/etc/systemd/system/rsnapshot.timer"
    ]
    debian_monitoring_server_template = [
        "/etc/zabbix/zabbix_server.conf",
        "/etc/zabbix/zabbix_agentd.conf",
        "/etc/snmp/snmpd.conf",
        "/etc/snmp/snmp.conf",
        "/usr/share/zabbix/alertscripts/",
        "/usr/share/zabbix/externalscripts/",
        "/var/log/zabbix/zabbix_server.log",
        "/var/log/zabbix/zabbix_agentd.log",
        "/etc/prometheus/prometheus.yml",
        "/etc/grafana/grafana.ini",
        "/var/lib/prometheus/data/",
        "/var/lib/grafana/",
        "/usr/sbin/snmpd",
        "/usr/bin/zabbix_server",
        "/usr/bin/zabbix_agentd",
        "/usr/bin/prometheus",
        "/usr/sbin/grafana-server"
    ]
    debian_database_server_template = [
        "/etc/mysql/mysql.conf.d/mysqld.cnf",
        "/etc/mysql/conf.d/client.cnf",
        "/var/lib/mysql/mysql",
        "/var/lib/mysql/my_database",
        "/var/lib/mysql/log_bin.index",
        "/var/lib/mysql/ibdata1",
        "/var/lib/mysql/ib_logfile0",
        "/var/lib/mysql/ib_logfile1",
        "/var/log/mysql/error.log",
        "/var/log/mysql/slow.log",
        "/etc/postgresql/14/main/postgresql.conf",
        "/etc/postgresql/14/main/pg_hba.conf",
        "/var/lib/postgresql/14/main/base/",
        "/var/lib/postgresql/14/main/global/",
        "/var/lib/postgresql/14/main/pg_xact/",
        "/var/lib/postgresql/14/main/pg_wal/",
        "/usr/bin/mysql",
        "/usr/bin/mysqldump",
        "/usr/bin/pg_dump",
        "/usr/bin/psql"
    ]
    debian_ftp_server_template = [
        "/etc/proftpd/proftpd.conf",
        "/etc/proftpd/tls.conf",
        "/etc/proftpd/conf.d/custom-vhosts.conf",
        "/etc/proftpd/ftpd.passwd",
        "/etc/proftpd/ftpusers",
        "/var/ftp/pub/upload/",
        "/var/ftp/pub/download/",
        "/var/log/proftpd/access.log",
        "/var/log/proftpd/auth.log",
        "/usr/lib/proftpd/proftpd-modules/mod_tls.so",
        "/usr/lib/proftpd/proftpd-modules/mod_sql.so",
        "/etc/ssl/certs/ftp.example.com.crt",
        "/etc/ssl/private/ftp.example.com.key",
        "/usr/sbin/proftpd",
        "/usr/bin/ftp"
    ]
    debian_mail_server_template = [
        "/etc/postfix/main.cf",
        "/etc/postfix/master.cf",
        "/etc/dovecot/dovecot.conf",
        "/etc/dovecot/conf.d/10-auth.conf",
        "/etc/dovecot/conf.d/10-ssl.conf",
        "/etc/dovecot/conf.d/15-mailboxes.conf",
        "/var/mail/vmail/example.com/user1/",
        "/var/mail/vmail/example.com/user2/",
        "/var/spool/postfix/active",
        "/var/spool/postfix/bounce",
        "/var/spool/postfix/defer",
        "/var/spool/postfix/deferred",
        "/var/log/mail.log",
        "/var/log/mail.err",
        "/etc/aliases",
        "/etc/postfix/virtual",
        "/etc/postfix/relay_domains",
        "/etc/ssl/certs/mail.example.com.crt",
        "/etc/ssl/private/mail.example.com.key",
        "/usr/sbin/postfix",
        "/usr/sbin/dovecot",
        "/usr/bin/mailq",
        "/usr/bin/newaliases"
    ]
    debian_web_server_template = [
        "/etc/apache2/apache2.conf",
        "/etc/apache2/envvars",
        "/etc/apache2/sites-available/000-default.conf",
        "/etc/apache2/sites-available/example.com.conf",
        "/etc/apache2/sites-enabled/000-default.conf",
        "/etc/apache2/sites-enabled/example.com.conf",
        "/var/www/html/index.php",
        "/var/www/html/style.css",
        "/var/www/html/scripts.js",
        "/var/www/html/uploads/file1.png",
        "/var/www/html/uploads/file2.jpg",
        "/etc/php/7.4/apache2/php.ini",
        "/etc/php/8.1/apache2/php.ini",
        "/var/log/apache2/access.log",
        "/var/log/apache2/error.log",
        "/etc/mysql/mysql.conf.d/mysqld.cnf",
        "/etc/mysql/debian.cnf",
        "/var/lib/mysql/ibdata1",
        "/var/lib/mysql/example_db",
        "/usr/lib/cgi-bin/",
        "/usr/share/phpmyadmin/config.inc.php",
        "/usr/share/phpmyadmin/tmp/sessions/",
        "/var/log/mysql/error.log",
        "/var/log/mysql/slow.log",
        "/etc/letsencrypt/live/example.com/fullchain.pem",
        "/etc/letsencrypt/live/example.com/privkey.pem",
        "/etc/cron.d/letsencrypt-renew",
        "/usr/sbin/apache2",
        "/usr/bin/mysql"
    ]

    learner.learn_from_template(general_server_template)
    learner.learn_from_template(web_server_template)
    learner.learn_from_template(docker_server_template)
    learner.learn_from_template(log_server_template)
    learner.learn_from_template(kubernetes_server_template)
    learner.learn_from_template(example_template)
    learner.learn_from_template(dev_server_template)
    learner.learn_from_template(debian_dns_server_template)
    learner.learn_from_template(debian_backup_server_template)
    learner.learn_from_template(debian_monitoring_server_template)
    learner.learn_from_template(debian_database_server_template)
    learner.learn_from_template(debian_ftp_server_template)
    learner.learn_from_template(debian_mail_server_template)
    learner.learn_from_template(debian_web_server_template)

    generated_template = learner.generate_template(count=20)

    print("Generated Template:")
    for path in generated_template:
        print(path)

    learner.save_memory()
