
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
import json

class CPUSchedulerGUI:
    def __init__(self, master):
        self.master = master
        self.master.title("CPU Scheduling Simulator")
        self.master.geometry("800x600")

        self.algorithm = tk.StringVar()
        self.algorithm.set("FCFS")
        self.quantum = tk.IntVar(value=2)

        self.process_data = []

        self.create_widgets()

    def create_widgets(self):
        # Top Frame
        top_frame = tk.Frame(self.master)
        top_frame.pack(pady=10)

        tk.Label(top_frame, text="Select Scheduling Algorithm:").pack(side=tk.LEFT)
        algo_menu = ttk.Combobox(top_frame, textvariable=self.algorithm, values=["FCFS", "SJF", "Priority", "Round Robin"])
        algo_menu.pack(side=tk.LEFT, padx=5)

        tk.Label(top_frame, text="Quantum (for RR):").pack(side=tk.LEFT)
        tk.Entry(top_frame, textvariable=self.quantum, width=5).pack(side=tk.LEFT, padx=5)

        # Input Count
        mid_frame = tk.Frame(self.master)
        mid_frame.pack()

        tk.Label(mid_frame, text="Number of Processes:").pack(side=tk.LEFT)
        self.num_entry = tk.Entry(mid_frame, width=5)
        self.num_entry.pack(side=tk.LEFT, padx=5)
        tk.Button(mid_frame, text="Generate Input Fields", command=self.generate_fields).pack(side=tk.LEFT)

        # Buttons for Save/Load
        save_load_frame = tk.Frame(self.master)
        save_load_frame.pack(pady=10)
        tk.Button(save_load_frame, text="Save Scenario", command=self.save_scenario).pack(side=tk.LEFT, padx=10)
        tk.Button(save_load_frame, text="Load Scenario", command=self.load_scenario).pack(side=tk.LEFT, padx=10)

        # Input Table
        self.table_frame = tk.Frame(self.master)
        self.table_frame.pack()

        # Action Button
        tk.Button(self.master, text="Run Scheduling", command=self.run_algorithm).pack(pady=10)

        # Output
        self.output_text = tk.Text(self.master, height=15, width=95)
        self.output_text.pack(pady=10)

    def generate_fields(self):
        for widget in self.table_frame.winfo_children():
            widget.destroy()

        try:
            self.num_processes = int(self.num_entry.get())
            self.entries = []
            tk.Label(self.table_frame, text="ID").grid(row=0, column=0)
            tk.Label(self.table_frame, text="Arrival Time").grid(row=0, column=1)
            tk.Label(self.table_frame, text="Burst Time").grid(row=0, column=2)
            tk.Label(self.table_frame, text="Priority").grid(row=0, column=3)

            for i in range(self.num_processes):
                row_entries = []
                tk.Label(self.table_frame, text=f"P{i+1}").grid(row=i+1, column=0)
                for j in range(3):
                    entry = tk.Entry(self.table_frame, width=10)
                    entry.grid(row=i+1, column=j+1)
                    row_entries.append(entry)
                self.entries.append(row_entries)
        except:
            messagebox.showerror("Error", "Invalid number of processes!")

    def get_input_data(self):
        self.process_data.clear()
        for i, row in enumerate(self.entries):
            try:
                at = int(row[0].get())
                bt = int(row[1].get())
                pr = int(row[2].get())
                self.process_data.append({"id": f"P{i+1}", "arrival": at, "burst": bt, "priority": pr})
            except:
                messagebox.showerror("Error", f"Invalid input at process {i+1}")
                return False
        return True

    def run_algorithm(self):
        if not self.get_input_data():
            return

        algo = self.algorithm.get()
        data = sorted(self.process_data, key=lambda x: x['arrival'])
        gantt = []
        output = ""

        n = len(data)
        wt, tat = [], []
        time = 0
        completed = 0

        if algo == "FCFS":
            for proc in data:
                if time < proc["arrival"]:
                    time = proc["arrival"]
                start = time
                time += proc["burst"]
                end = time
                wt.append(start - proc["arrival"])
                tat.append(end - proc["arrival"])
                gantt.append((proc["id"], start, end))

        elif algo == "SJF":
            ready = []
            i = 0
            while completed < n:
                while i < n and data[i]["arrival"] <= time:
                    ready.append(data[i])
                    i += 1
                if not ready:
                    time = data[i]["arrival"]
                    continue
                ready.sort(key=lambda x: x["burst"])
                proc = ready.pop(0)
                start = time
                time += proc["burst"]
                end = time
                wt.append(start - proc["arrival"])
                tat.append(end - proc["arrival"])
                gantt.append((proc["id"], start, end))
                completed += 1

        elif algo == "Priority":
            ready = []
            i = 0
            while completed < n:
                while i < n and data[i]["arrival"] <= time:
                    ready.append(data[i])
                    i += 1
                if not ready:
                    time = data[i]["arrival"]
                    continue
                ready.sort(key=lambda x: x["priority"])
                proc = ready.pop(0)
                start = time
                time += proc["burst"]
                end = time
                wt.append(start - proc["arrival"])
                tat.append(end - proc["arrival"])
                gantt.append((proc["id"], start, end))
                completed += 1

        elif algo == "Round Robin":
            quantum = self.quantum.get()
            ready = []
            time = 0
            queue = []
            i = 0
            rt = [p["burst"] for p in data]
            at = [p["arrival"] for p in data]
            done = [False] * n
            rem = n

            while rem > 0:
                for j in range(n):
                    if at[j] <= time and not done[j] and j not in queue:
                        queue.append(j)
                if not queue:
                    time += 1
                    continue
                idx = queue.pop(0)
                start = time
                if rt[idx] <= quantum:
                    time += rt[idx]
                    end = time
                    wt.append(time - data[idx]["arrival"] - data[idx]["burst"])
                    tat.append(time - data[idx]["arrival"])
                    rt[idx] = 0
                    done[idx] = True
                    rem -= 1
                else:
                    time += quantum
                    rt[idx] -= quantum
                    queue.append(idx)
                    end = time
                gantt.append((data[idx]["id"], start, end))

        else:
            messagebox.showerror("Error", "Unknown Algorithm")
            return

        # Output
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, "ID\tAT\tBT\tWT\tTAT\n")
        for i, p in enumerate(data):
            self.output_text.insert(tk.END, f"{p['id']}\t{p['arrival']}\t{p['burst']}\t{wt[i]}\t{tat[i]}\n")
        avg_wt = sum(wt) / n
        avg_tat = sum(tat) / n
        self.output_text.insert(tk.END, f"\nAverage Waiting Time: {avg_wt:.2f}\n")
        self.output_text.insert(tk.END, f"Average Turnaround Time: {avg_tat:.2f}\n")
        self.output_text.insert(tk.END, f"CPU Utilization: 100.00%\n")

        self.plot_gantt(gantt)

    def plot_gantt(self, gantt):
        fig, ax = plt.subplots()
        for i, (pid, start, end) in enumerate(gantt):
            ax.broken_barh([(start, end - start)], (10, 9), facecolors=('tab:blue'))
            ax.text((start + end) / 2, 14, pid, ha='center', va='center', color='white')
        ax.set_ylim(5, 35)
        ax.set_xlim(0, gantt[-1][2] + 2)
        ax.set_xlabel("Time")
        ax.set_yticks([])
        ax.set_title("Gantt Chart")
        plt.tight_layout()
        plt.show()

    def save_scenario(self):
        if not self.get_input_data():
            return
        file = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")])
        if file:
            with open(file, "w") as f:
                json.dump(self.process_data, f)
            messagebox.showinfo("Saved", "Scenario saved successfully.")

    def load_scenario(self):
        file = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
        if file:
            with open(file, "r") as f:
                self.process_data = json.load(f)
            self.num_entry.delete(0, tk.END)
            self.num_entry.insert(0, len(self.process_data))
            self.generate_fields()
            for i, proc in enumerate(self.process_data):
                self.entries[i][0].insert(0, proc["arrival"])
                self.entries[i][1].insert(0, proc["burst"])
                self.entries[i][2].insert(0, proc["priority"])

# Run the app
root = tk.Tk()
app = CPUSchedulerGUI(root)
root.mainloop()
