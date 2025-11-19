from system_monitor.cpu import get_cpu_usage
from system_monitor.memory import get_memory_usage
from system_monitor.disk import get_disk_usage

from process_manager.list_processes import list_all_processes
from process_manager.search_process import search_process
from process_manager.kill_process import kill_process

from pod_manager.controller import create_pod, list_pods, delete_pod

from network_scanner.ping import ping_host
from network_scanner.host import get_hostname, get_ip
from network_scanner.scan import scan_network
from network_scanner.internet import check_internet

from file_analyzer.count import count_files
from file_analyzer.duplicates import find_duplicates
from file_analyzer.large_files import large_files

while True:
    print("\n=== SYSTEM TOOLKIT ===")
    print("1. System Monitor")
    print("2. Process Manager")
    print("3. Pod Manager")
    print("4. Network Scanner")
    print("5. File Analyzer")
    print("6. Exit")

    choice = input("Enter choice: ")

    # ===== System Monitor =====
    if choice == "1":
        while True:
            print("\n--- System Monitor ---")
            print("a. CPU Usage")
            print("b. Memory Usage")
            print("c. Disk Usage")
            print("d. Back")
            sub = input("Choose: ")

            if sub == "a": print(get_cpu_usage())
            elif sub == "b": print(get_memory_usage())
            elif sub == "c": print(get_disk_usage())
            elif sub == "d": break
            else: print("Invalid option!")

    # ===== Process Manager =====
    elif choice == "2":
        while True:
            print("\n--- Process Manager ---")
            print("a. List Processes")
            print("b. Search Process")
            print("c. Kill Process")
            print("d. Back")
            sub = input("Choose: ")

            if sub == "a":
                for p in list_all_processes(): print(p)
            elif sub == "b":
                name = input("Process name: ")
                print(search_process(name))
            elif sub == "c":
                pid = int(input("PID: "))
                print(kill_process(pid))
            elif sub == "d": break
            else: print("Invalid option!")

    # ===== Pod Manager =====
    elif choice == "3":
        while True:
            print("\n--- Pod Manager ---")
            print("a. Create Pod")
            print("b. List Pods")
            print("c. Delete Pod")
            print("d. Back")
            sub = input("Choose: ")

            if sub == "a":
                name = input("Pod name: ")
                cpu = input("CPU: ")
                ram = input("RAM: ")
                print(create_pod(name, cpu, ram))
            elif sub == "b": print(list_pods())
            elif sub == "c":
                name = input("Pod name: ")
                print(delete_pod(name))
            elif sub == "d": break
            else: print("Invalid option!")

    # ===== Network Scanner =====
    elif choice == "4":
        while True:
            print("\n--- Network Scanner ---")
            print("a. Ping Host")
            print("b. Hostname/IP")
            print("c. Scan Network")
            print("d. Internet Status")
            print("e. Back")
            sub = input("Choose: ")

            if sub == "a":
                ip = input("Enter IP: ")
                print(ping_host(ip))
            elif sub == "b":
                print("Hostname:", get_hostname())
                print("IP:", get_ip())
            elif sub == "c": print("Active Hosts:", scan_network())
            elif sub == "d": print(check_internet())
            elif sub == "e": break
            else: print("Invalid option!")

    # ===== File Analyzer =====
    elif choice == "5":
        path = input("Enter folder path: ")
        while True:
            print("\n--- File Analyzer ---")
            print("a. Count Files")
            print("b. Find Duplicates")
            print("c. Large Files")
            print("d. Back")
            sub = input("Choose: ")

            if sub == "a": print(count_files(path))
            elif sub == "b": print(find_duplicates(path))
            elif sub == "c":
                size = int(input("Min size MB: "))
                print(large_files(path, size))
            elif sub == "d": break
            else: print("Invalid option!")

    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
