# 🛠️ System Management Toolkit (Python Package Project)

A collaborative **5-member Python package** that provides a complete system utility toolkit including:

🔹 **System Monitoring**  
🔹 **Process Management**  
🔹 **Pod Simulation (like Kubernetes)**  
🔹 **Network Scanner**  
🔹 **File Analyzer**

This project demonstrates:
- Modular programming with packages
- Real-world operating system interaction
- File I/O & JSON storage
- CLI-based utilities
- Team collaboration using Python

---

## 📂 Project Structure

```
system_toolkit/
│
├── system_monitor/        # CPU, RAM, Disk monitoring
├── process_manager/       # List, Search, Kill processes
├── pod_manager/           # Create, List, Delete Pods (JSON)
├── network_scanner/       # Ping, Host, IP, Scan Network, Internet
├── file_analyzer/         # Count, Duplicate Finder, Large File Finder
│
└── main.py                # Integrated CLI Menu
```

---

## 🧩 Module Overview

### 🟦 1) System Monitor
📍 `system_monitor/`  
Monitors system resources using **psutil**.

| Feature | Description |
|--------|-------------|
| CPU Monitor | Shows CPU usage in % |
| Memory Monitor | Shows RAM usage in % |
| Disk Monitor | Shows Disk usage in % |

🔧 **Library Used:** `psutil`

---

### 🟥 2) Process Manager
📍 `process_manager/`  
Controls system processes similar to Task Manager.

| Feature | Description |
|--------|-------------|
| List Processes | Displays all running processes |
| Search Process | Finds any process by name |
| Kill Process | Terminates process by its PID |

🔧 **Library Used:** `psutil`

---

### 🟩 3) Pod Manager (Simulation)
📍 `pod_manager/`  
Simulates Kubernetes-style pod management using `pods.json`.

| Feature | Description |
|--------|-------------|
| Create Pod | Stores Pod Name + CPU + RAM |
| List Pods | Displays stored pods |
| Delete Pod | Removes a pod entry |

🔧 **Storage:** JSON File

---

### 🟨 4) Network Scanner
📍 `network_scanner/`  
Provides local and internet connectivity tools.

| Feature | Description |
|--------|-------------|
| Ping Host | Check device availability |
| Host Info | Shows hostname & local IP |
| Scan Network | Detects active devices in LAN |
| Internet Check | Tests connectivity to Google |

🔧 **Libraries Used:** `os`, `socket`, `urllib.request`

---

### 🟪 5) File Analyzer
📍 `file_analyzer/`  
Analyzes files in a given directory.

| Feature | Description |
|--------|-------------|
| Count Files | Counts number of files |
| Find Duplicates | Detects duplicate files via file hashing |
| Large Files | Lists files above specific size |

🔧 **Libraries Used:** `os`, `hashlib`

---

## 💻 Installation & Setup

### ✔ 1. Install Required Package
```
pip install psutil
```

### ▶️ 2. Run the Application
Move into the project folder and run:
```
python main.py
```

---

## 📌 Usage (Program Menu)

When you run the project, you will see:

```
=== SYSTEM TOOLKIT ===
1. System Monitor
2. Process Manager
3. Pod Manager
4. Network Scanner
5. File Analyzer
6. Exit
```

Navigate using numbers and submenus.

---

## 👥 Team Members & Contribution

| Member Name | USN | Contribution | Module |
|-------------|-----|--------------|--------|
| **Faheem K** | 24MCAR0123 | Hardware Monitoring | System Monitor |
| **Hashir Muhammed** | 24MCAR0142 | OS Processes Control & Overall Integration | Process Manager + Full Integration |
| **Mishal KS** | 24MCAR0156 | Pod Simulation & JSON Storage | Pod Manager |
| **Indrajith KS** | 24MCAR0145 | Network Utilities & Scanner Tools | Network Scanner |
| **Ihasan S Ibrahim** | 24MCAR0144 | File System Utilities & Hashing | File Analyzer |

---

## 🧠 Concepts Used

✔ Python Packages & Modular Code  
✔ JSON File Handling  
✔ OS & Process Management  
✔ Networking & Ping Utilities  
✔ File Hashing & Directory Scan  
✔ CLI-based User Interaction  

---

## 🚀 Future Enhancements

🔮 Planned Future Improvements:
- GUI version using Tkinter / PyQT
- Docker & Real Kubernetes Monitoring
- Logging of process or pod actions
- Dark mode themed terminal output
- Process Priority Control

---

## 🎉 Conclusion

The **System Management Toolkit** demonstrates how Python packages can work together to build a realistic system tool application similar to OS utilities.

This project showcases:
- Team collaboration  
- Practical system programming  
- Reusable modular design  
- Real-world applications in OS, DevOps & Networking  

🔰 *This toolkit can be extended for cybersecurity, cloud computing, DevOps, and system administration tools.*

---

🚀 **GitHub Deployment • Open Source Learning Project**
