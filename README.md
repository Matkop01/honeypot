This is honeypot project which will be used for my university work
# Python SSH Honeypot

A lightweight, interactive SSH honeypot written in Python using `paramiko`. This project simulates a functional Debian Linux environment to capture, log, and analyze attacker behavior, credential stuffing, and payload deployment attempts without exposing the real host operating system.

---

## 🛡️ Key Features

* **Interactive Shell Simulation:** Mimics a real bash shell with functional commands, realistic delays, and standard Linux output.
* **Strict Path Sandboxing:** Uses custom path resolution (`os.path.commonprefix`) to mathematically trap attackers inside a virtual filesystem (`/root`), preventing directory traversal (`../../`) attacks.
* **Dynamic Fake Filesystem:** Automatically generates a realistic filesystem populated with dummy files using the `Faker` library and custom templates.
* **Payload Capture:** Simulates `wget` and `curl` to trick attackers into revealing the URLs of their malicious payloads, generating dummy files in response to keep them engaged.
* **Text Editing:** Includes a simulated, sandboxed `nano` editor to capture attacker scripts written directly into the terminal.
* **Detailed Logging:** Logs all login attempts (successes and failures), executed commands, and edited file contents to a local log file.

## 🚀 Supported Commands

The honeypot currently simulates the following commands:  
`cd`, `ls`, `pwd`, `cat`, `mkdir`, `touch`, `rm`, `nano`, `echo`, `clear`, `wget`, `curl`, `ps`, `history`, `whoami`, `id`, `uname`, `uptime`, `exit`, `logout`.

Any unrecognized command will safely return a `bash: [cmd]: command not found` error to maintain the illusion of a real system without risking arbitrary code execution on the host.

---

## 📋 Prerequisites

* Python 3.8+
* `paramiko`
* `faker`

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/yourusername/python-ssh-honeypot.git](https://github.com/yourusername/python-ssh-honeypot.git)
   cd python-ssh-honeypot
   ```

2. **Install dependencies:**
   It is recommended to use a virtual environment. Install the required libraries using:
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate an RSA Key:**
   Paramiko requires an RSA private key to initialize the SSH server. Generate one in the root of the project directory and name it `key`:
   ```bash
   ssh-keygen -t rsa -f key -N ""
   ```

4. **Run the server:**
   ```bash
   python main.py
   ```
   *Note: Upon the first run, `fileSystem.py` will automatically generate the fake `/root` filesystem directory.*

---

## 🌐 Network Configuration

By default, the honeypot listens on **port 2222** to avoid conflicting with your host machine's actual SSH server (port 22) and to allow running without root/sudo privileges. 

To capture real attacks, you should redirect traffic from external port 22 to internal port 2222. On Linux, you can do this using `iptables`:
```bash
sudo iptables -t nat -A PREROUTING -p tcp --dport 22 -j REDIRECT --to-port 2222
```

## 📜 Logging

All interactions are logged in `a.txt` (or your configured log file). The log captures:
* Timestamped login attempts (Failed/Success)
* Every command executed during a session
* Contents of files created or edited using `nano`

## ⚠️ Security Disclaimer

While this honeypot is designed to securely sandbox attackers by not utilizing `subprocess` for host execution, running any honeypot carries inherent risks. 
* **Do not** run this on a production server containing sensitive data.
* It is highly recommended to run this application inside an isolated Docker container or a dedicated Virtual Machine (VM) on an isolated VLAN.
