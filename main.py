import random
import socket
import time
import paramiko
import threading
import os
from datetime import datetime

# Local modules for honeypot simulation
import fileSystem
import proccessGenerator

# Configuration
LOGFILE = 'a.txt'
# Resolve to absolute path to ensure accurate path bounds checking later
BASE_FS_DIR = os.path.abspath(os.path.join(os.getcwd(), "root"))

# Hardcoded credentials for the honeypot
VALID_USERS = {
    "root": "root",
    "user2": "password2"
}


class SSHServer(paramiko.ServerInterface):
    """Overrides paramiko base class to handle authentication and shell requests."""

    def __init__(self):
        self.event = threading.Event()
        self.username = None

    def check_auth_password(self, username, password):
        """Validate credentials against our predefined list and log the attempt."""
        if username in VALID_USERS and VALID_USERS[username] == password:
            self.username = username
            with open(LOGFILE, "a") as log:
                log.write(f"[{datetime.now()}] SUCCESS: {username}:{password}\n")
            return paramiko.AUTH_SUCCESSFUL

        with open(LOGFILE, "a") as log:
            log.write(f"[{datetime.now()}] FAILED: {username}:{password}\n")
        return paramiko.AUTH_FAILED

    def check_channel_request(self, kind, chanid):
        if kind == "session":
            return paramiko.OPEN_SUCCEEDED
        return paramiko.OPEN_FAILED_ADMINISTRATIVELY_PROHIBITED

    def check_channel_pty_request(self, channel, term, width, height, pixelwidth, pixelheight, modes):
        # Accept all PTY requests to mimic a standard server
        return True

    def check_channel_shell_request(self, channel):
        return True


def shellMessage(input_str):
    """Formats output for standard 80-col terminal and appends CRLF for SSH."""
    input_str = str(input_str)
    if len(input_str) < 80:
        wrapped_text = input_str + (" " * (80 - len(input_str) % 80))
    else:
        wrapped_text = input_str

    if not wrapped_text.endswith('\n'):
        wrapped_text += '\r\n'
    return wrapped_text


def resolve_virtual_path(current_dir, target):
    """
    Resolves virtual paths to physical paths on the host.
    Includes strict directory traversal prevention (chroot-like behavior).
    """
    if target.startswith('/'):
        virtual_path = os.path.normpath(target)
    else:
        virtual_path = os.path.normpath(os.path.join(current_dir, target))

    if not virtual_path.startswith('/'):
        virtual_path = '/' + virtual_path

    virtual_path = virtual_path.replace('\\', '/')

    physical_path = os.path.abspath(os.path.join(BASE_FS_DIR, virtual_path.lstrip('/')))

    # Sandboxing check: Ensure resolved path doesn't escape the base directory
    if not os.path.commonprefix([physical_path, BASE_FS_DIR]) == BASE_FS_DIR:
        return '/', BASE_FS_DIR

    return virtual_path, physical_path


def shell_handler(channel):
    """Main REPL loop for the simulated SSH session."""
    loading_messages = [
        "Welcome to Debian GNU/Linux!",
        "Initializing system...",
        "Loading system configurations...",
        "Mounting filesystems...",
        "Starting SSH server...",
        "System ready.",
        "Welcome to your Debian system!"
    ]

    # Simulate boot/login delay
    for message in loading_messages:
        channel.send(shellMessage(message))
        time.sleep(random.random() * 0.2 + 0.1)

    current_directory = "/root"
    user = "root"
    hostname = "honeypot"
    session_history = []

    def get_prompt():
        return f"{user}@{hostname}:{current_directory}$ "

    try:
        while True:
            channel.send(get_prompt())
            input_buffer = ""

            # Handle character-by-character input
            while True:
                data = channel.recv(1).decode("utf-8", errors="ignore")
                if data in ("\r", "\n"):
                    channel.send("\r\n")
                    break
                if data in ("\x7f", "\x08"):  # Handle backspace
                    if len(input_buffer) > 0:
                        input_buffer = input_buffer[:-1]
                        channel.send("\b \b")
                else:
                    input_buffer += data
                    channel.send(data)

            command = input_buffer.strip()

            if command:
                session_history.append(command)
                with open(LOGFILE, "a") as log:
                    log.write(f"[{datetime.now()}] COMMAND - {user} : {command}\n")

            if not command:
                continue

            # Parse command and arguments
            parts = command.split(" ", 1)
            cmd = parts[0].lower()
            args = parts[1] if len(parts) > 1 else ""

            if cmd in ["exit", "logout"]:
                channel.send(shellMessage("logout\r\nConnection to honeypot closed."))
                break

            elif cmd == "clear":
                # ANSI escape code to clear screen
                channel.send("\033[2J\033[H")
                continue

            elif cmd == "cd":
                if not args or args == "~":
                    current_directory = "/root"
                else:
                    virt_path, phys_path = resolve_virtual_path(current_directory, args)
                    if os.path.isdir(phys_path):
                        current_directory = virt_path
                    else:
                        channel.send(shellMessage(f"bash: cd: {args}: No such file or directory"))
                continue

            elif cmd == "pwd":
                channel.send(shellMessage(current_directory))
                continue

            elif cmd == "ls":
                # Strip simple flags (e.g., -l, -la) to evaluate the target path
                path_arg = args
                if args.startswith("-"):
                    parts = args.split(" ", 1)
                    path_arg = parts[1] if len(parts) > 1 else "."
                else:
                    path_arg = args if args else "."

                virt_path, phys_path = resolve_virtual_path(current_directory, path_arg)
                try:
                    items = os.listdir(phys_path)
                    channel.send(shellMessage("  ".join(items)))
                except FileNotFoundError:
                    channel.send(shellMessage(f"ls: cannot access '{path_arg}': No such file or directory"))
                continue

            elif cmd == "cat":
                if not args:
                    channel.send(shellMessage("cat: missing operand"))
                    continue
                _, phys_path = resolve_virtual_path(current_directory, args)
                try:
                    with open(phys_path, "r") as f:
                        channel.send(shellMessage(f.read()))
                except FileNotFoundError:
                    channel.send(shellMessage(f"cat: {args}: No such file or directory"))
                except IsADirectoryError:
                    channel.send(shellMessage(f"cat: {args}: Is a directory"))
                continue

            elif cmd == "mkdir":
                if not args:
                    channel.send(shellMessage("mkdir: missing operand"))
                    continue
                _, phys_path = resolve_virtual_path(current_directory, args)
                try:
                    os.makedirs(phys_path, exist_ok=True)
                except Exception:
                    channel.send(shellMessage(f"mkdir: cannot create directory '{args}': Permission denied"))
                continue

            elif cmd == "touch":
                if not args:
                    channel.send(shellMessage("touch: missing file operand"))
                    continue
                _, phys_path = resolve_virtual_path(current_directory, args)
                try:
                    with open(phys_path, 'a'):
                        os.utime(phys_path, None)
                except Exception:
                    pass  # Fail silently to maintain illusion
                continue

            elif cmd == "rm":
                if not args:
                    channel.send(shellMessage("rm: missing operand"))
                    continue
                # Strip common force/recursive flags for basic simulation
                target_file = args.replace("-rf ", "").replace("-r ", "").replace("-f ", "").strip()
                _, phys_path = resolve_virtual_path(current_directory, target_file)
                try:
                    if os.path.isdir(phys_path):
                        channel.send(shellMessage(f"rm: cannot remove '{target_file}': Is a directory"))
                    else:
                        os.remove(phys_path)
                except FileNotFoundError:
                    channel.send(shellMessage(f"rm: cannot remove '{target_file}': No such file or directory"))
                continue

            elif cmd == "nano":
                if not args:
                    channel.send(shellMessage("Usage: nano <filename>"))
                    continue

                _, phys_path = resolve_virtual_path(current_directory, args)
                channel.send(shellMessage(f"Opening {args}. Press Ctrl+X to save and exit.\r\n"))

                lines = []
                current_line = ""

                # Nano session REPL
                while True:
                    data = channel.recv(1).decode("utf-8", errors="ignore")

                    if data == "\x18":  # Ctrl+X
                        break

                    if data in ("\n", "\r"):
                        lines.append(current_line)
                        channel.send("\r\n")
                        current_line = ""
                    elif data in ("\x7f", "\x08"):
                        if current_line:
                            current_line = current_line[:-1]
                            channel.send("\b \b")
                    else:
                        current_line += data
                        channel.send(data)

                if current_line:
                    lines.append(current_line)

                content = "\n".join(lines)

                # Save file locally if directory exists, fail silently if not
                try:
                    os.makedirs(os.path.dirname(phys_path), exist_ok=True)
                    with open(phys_path, "w") as f:
                        f.write(content)
                except Exception:
                    pass

                with open(LOGFILE, "a") as log:
                    log.write(f"[{datetime.now()}] Edited file: {args} with content:\n{content}\n")

                channel.send(shellMessage(f"\r\nFile {args} saved."))
                continue

            elif cmd in ["wget", "curl"]:
                if not args:
                    channel.send(shellMessage(f"{cmd}: missing URL"))
                    continue

                # Extract filename from URL or default to index.html
                filename = "index.html"
                if '/' in args:
                    filename = args.split('/')[-1].split('?')[0]

                # Simulate download process
                if cmd == "wget":
                    channel.send(shellMessage(f"--{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}--  {args}"))
                    channel.send(shellMessage(
                        f"Resolving host... {random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}"))
                    time.sleep(1)
                    channel.send(shellMessage("Connecting to host... connected."))
                    channel.send(shellMessage("HTTP request sent, awaiting response... 200 OK"))
                    channel.send(
                        shellMessage(f"Length: {random.randint(1000, 50000)} (unspecified) [application/octet-stream]"))
                    channel.send(shellMessage(f"Saving to: '{filename}'\n"))
                    time.sleep(1.5)
                    channel.send(shellMessage(f"'{filename}' saved\n"))
                else:
                    time.sleep(1)
                    channel.send(
                        shellMessage("  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current"))
                    channel.send(
                        shellMessage("                                 Dload  Upload   Total   Spent    Left  Speed"))
                    channel.send(
                        shellMessage("100 8591k  100 8591k    0     0  954k      0 --:--:-- --:--:-- --:--:-- 1045k\n"))

                # Write a dummy payload to filesystem
                _, phys_path = resolve_virtual_path(current_directory, filename)
                try:
                    with open(phys_path, "w") as f:
                        f.write("#!/bin/bash\n# Dummy payload\necho 'Execute successful'\n")
                except Exception:
                    pass
                continue

            elif cmd == "echo":
                channel.send(shellMessage(args))
                continue

            elif cmd == "history":
                for idx, val in enumerate(session_history):
                    channel.send(shellMessage(f"  {idx + 1}  {val}"))
                continue

            elif cmd == "ps":
                number = random.randint(5, 49)
                channel.send(shellMessage("  PID TTY          TIME CMD"))
                for _ in range(number):
                    channel.send(shellMessage(" " + proccessGenerator.generateRandomProcesses()))
                continue

            elif cmd == "whoami":
                channel.send(shellMessage(user))
                continue

            elif cmd == "id":
                channel.send(shellMessage(f"uid=0({user}) gid=0({user}) groups=0({user})"))
                continue

            elif cmd == "uname":
                if "-a" in args:
                    channel.send(
                        shellMessage(f"Linux {hostname} 5.10.0-9-amd64 #1 SMP Debian 5.10.70-1 x86_64 GNU/Linux"))
                else:
                    channel.send(shellMessage("Linux"))
                continue

            elif cmd == "uptime":
                channel.send(shellMessage(
                    f" {datetime.now().strftime('%H:%M:%S')} up {random.randint(1, 100)} days, {random.randint(1, 23)}:{random.randint(10, 59)},  1 user,  load average: 0.00, 0.01, 0.00"))
                continue

            else:
                # Catch-all for unhandled commands to prevent fallback to host execution
                channel.send(shellMessage(f"bash: {cmd}: command not found"))

    except Exception as e:
        print(f"Shell error: {e}")
    finally:
        channel.close()


def handle_connection(client_sock):
    """Initializes Paramiko transport and starts the SSH server interface."""
    try:
        transport = paramiko.Transport(client_sock)
        # Requires 'key' file generated via `ssh-keygen -t rsa -f key`
        server_key = paramiko.RSAKey.from_private_key_file('key')
        transport.add_server_key(server_key)
        ssh = SSHServer()
        transport.start_server(server=ssh)

        chan = transport.accept(20)
        if chan is None:
            raise Exception("No channel allocated.")

        shell_handler(chan)
    except Exception as e:
        print(f"Connection error: {e}")
    finally:
        client_sock.close()


def main():
    """Binds the socket and listens for incoming SSH connections."""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # Listen on alternate port. Use iptables or Docker to forward 22 -> 2222
    server_socket.bind(('', 2222))
    server_socket.listen(5)

    print("Secure SSH Honeypot listening on port 2222...")
    while True:
        try:
            client_socket, client_addr = server_socket.accept()
            print(f"Got connection from {client_addr}")
            t = threading.Thread(target=handle_connection, args=(client_socket,))
            t.daemon = True
            t.start()
        except KeyboardInterrupt:
            print("Shutting down the server...")
            server_socket.close()
            break
        except Exception as e:
            print(f"Server error: {e}")


if __name__ == '__main__':
    # Initialize the virtual filesystem before accepting connections
    os.makedirs(BASE_FS_DIR, exist_ok=True)
    fileSystem.generateSystem("/root")
    main()