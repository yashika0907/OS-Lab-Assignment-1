# ==============================
# CPU Scheduling (FCFS & SJF)
# ==============================

class Process:
    def __init__(self, pid, at, bt):
        self.pid = pid
        self.at = at
        self.bt = bt
        self.ct = 0
        self.tat = 0
        self.wt = 0


# -------- Input --------
def take_input():
    n = int(input("Enter number of processes: "))
    processes = []

    for i in range(n):
        print(f"\nProcess {i+1}")
        pid = input("Enter PID: ")
        at = int(input("Enter Arrival Time: "))
        bt = int(input("Enter Burst Time: "))
        processes.append(Process(pid, at, bt))

    return processes


# -------- Display --------
def display(processes):
    print("\nPID\tAT\tBT")
    for p in processes:
        print(f"{p.pid}\t{p.at}\t{p.bt}")


# -------- FCFS --------
def fcfs(processes):
    processes.sort(key=lambda x: x.at)

    time = 0
    gantt = []

    for p in processes:
        if time < p.at:
            time = p.at  # CPU idle

        start = time
        time += p.bt

        p.ct = time
        p.tat = p.ct - p.at
        p.wt = p.tat - p.bt

        gantt.append((p.pid, start, time))

    return gantt


# -------- SJF (Non-Preemptive) --------
def sjf(processes):
    processes.sort(key=lambda x: x.at)

    completed = []
    ready = []
    time = 0
    gantt = []

    while len(completed) < len(processes):

        # Add arrived processes to ready queue
        for p in processes:
            if p not in ready and p not in completed and p.at <= time:
                ready.append(p)

        if not ready:
            time += 1
            continue

        # Pick shortest job
        ready.sort(key=lambda x: x.bt)
        current = ready.pop(0)

        start = time
        time += current.bt

        current.ct = time
        current.tat = current.ct - current.at
        current.wt = current.tat - current.bt

        gantt.append((current.pid, start, time))
        completed.append(current)

    return gantt


# -------- Print Result Table --------
def print_result(processes):
    print("\nPID\tAT\tBT\tCT\tTAT\tWT")
    for p in processes:
        print(f"{p.pid}\t{p.at}\t{p.bt}\t{p.ct}\t{p.tat}\t{p.wt}")


# -------- Gantt Chart --------
def print_gantt(gantt):
    print("\nGantt Chart:")
    for p in gantt:
        print(f"| {p[0]} ", end="")
    print("|")

    print(gantt[0][1], end="")
    for p in gantt:
        print(f"\t{p[2]}", end="")
    print()


# -------- Average Calculation --------
def calculate_avg(processes):
    total_wt = sum(p.wt for p in processes)
    total_tat = sum(p.tat for p in processes)

    avg_wt = total_wt / len(processes)
    avg_tat = total_tat / len(processes)

    return avg_wt, avg_tat


# ==============================
# MAIN PROGRAM
# ==============================
processes = take_input()

print("\n--- Input Processes ---")
display(processes)

# ---------- FCFS ----------
fcfs_processes = [Process(p.pid, p.at, p.bt) for p in processes]
fcfs_gantt = fcfs(fcfs_processes)

print("\n--- FCFS Result ---")
print_result(fcfs_processes)
print_gantt(fcfs_gantt)

avg_wt, avg_tat = calculate_avg(fcfs_processes)
print(f"Average Waiting Time: {avg_wt:.2f}")
print(f"Average Turnaround Time: {avg_tat:.2f}")

# ---------- SJF ----------
sjf_processes = [Process(p.pid, p.at, p.bt) for p in processes]
sjf_gantt = sjf(sjf_processes)

print("\n--- SJF Result ---")
print_result(sjf_processes)
print_gantt(sjf_gantt)

avg_wt, avg_tat = calculate_avg(sjf_processes)
print(f"Average Waiting Time: {avg_wt:.2f}")
print(f"Average Turnaround Time: {avg_tat:.2f}")





