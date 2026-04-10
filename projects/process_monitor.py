"""
Process Monitor Tool
CS510 - Operating Systems

This program monitors system performance by displaying:
- CPU usage
- Memory usage
- Top running processes

This demonstrates basic OS concepts like process management and resource monitoring.
"""

import psutil
import time

def get_cpu_usage():
    """Returns current CPU usage percentage."""
    return psutil.cpu_percent(interval=1)

def get_memory_usage():
    """Returns memory usage statistics."""
    memory = psutil.virtual_memory()
    return memory.percent, memory.used, memory.total

def get_top_processes(limit=5):
    """
    Returns a list of top processes sorted by CPU usage.
    """
    processes = []

    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    # Sort by CPU usage (highest first)
    processes = sorted(processes, key=lambda x: x['cpu_percent'], reverse=True)

    return processes[:limit]

def monitor_system():
    """Main function to monitor and display system stats."""
    print("=== System Monitor Started ===\n")

    while True:
        cpu = get_cpu_usage()
        mem_percent, mem_used, mem_total = get_memory_usage()
        top_procs = get_top_processes()

        print(f"CPU Usage: {cpu}%")
        print(f"Memory Usage: {mem_percent}% ({mem_used // (1024**2)}MB / {mem_total // (1024**2)}MB)\n")

        print("Top Processes:")
        for proc in top_procs:
            print(f"PID: {proc['pid']}, Name: {proc['name']}, CPU: {proc['cpu_percent']}%")

        print("\n" + "="*50 + "\n")

        time.sleep(3)

if __name__ == "__main__":
    monitor_system()
