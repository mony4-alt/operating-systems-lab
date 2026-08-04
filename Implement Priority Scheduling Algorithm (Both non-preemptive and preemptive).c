#include <stdio.h>
#include <stdbool.h>

#define MAX 100

typedef struct {
    int pid, at, bt, rt, priority;
    int wt, tat, ct, start;
    bool completed;
} Process;

void inputProcesses(Process p[], int n) {
    printf("Enter Arrival Time, Burst Time and Priority for each process:\n");
    for (int i = 0; i < n; i++) {
        p[i].pid = i + 1;
        printf("Process %d:\n", p[i].pid);
        printf("Arrival Time: ");
        scanf("%d", &p[i].at);
        printf("Burst Time: ");
        scanf("%d", &p[i].bt);
        printf("Priority (Lower value = Higher priority): ");
        scanf("%d", &p[i].priority);
        p[i].rt = p[i].bt;
        p[i].completed = false;
    }
}

void printTable(Process p[], int n) {
    float avgWT = 0, avgTAT = 0;
    printf("\nPID\tAT\tBT\tPR\tCT\tTAT\tWT\n");
    for (int i = 0; i < n; i++) {
        p[i].wt = p[i].tat - p[i].bt;
        avgWT += p[i].wt;
        avgTAT += p[i].tat;
        printf("P%d\t%d\t%d\t%d\t%d\t%d\t%d\n", p[i].pid, p[i].at, p[i].bt, p[i].priority, p[i].ct, p[i].tat, p[i].wt);
    }
    printf("\nAverage Waiting Time = %.2f\n", avgWT / n);
    printf("Average Turnaround Time = %.2f\n", avgTAT / n);
}

void ganttChart(int timeline[], int t) {
    printf("\nGantt Chart:\n|");
    for (int i = 0; i < t; i++) {
        if (i == 0 || timeline[i] != timeline[i - 1]) {
            printf(" P%d |", timeline[i]);
        }
    }
    printf("\n");
}

void priorityNonPreemptive(Process p[], int n) {
    int completed = 0, time = 0, timeline[1000], idx;

    while (completed < n) {
        int min_priority = 9999;
        idx = -1;

        for (int i = 0; i < n; i++) {
            if (p[i].at <= time && !p[i].completed && p[i].priority < min_priority) {
                min_priority = p[i].priority;
                idx = i;
            }
        }

        if (idx != -1) {
            p[idx].start = time;
            time += p[idx].bt;
            p[idx].ct = time;
            p[idx].tat = p[idx].ct - p[idx].at;
            p[idx].completed = true;
            completed++;

            for (int t = p[idx].start; t < p[idx].ct; t++)
                timeline[t] = p[idx].pid;
        } else {
            time++;
        }
    }

    printTable(p, n);
    ganttChart(timeline, time);
}

void priorityPreemptive(Process p[], int n) {
    int completed = 0, time = 0, timeline[1000], idx;

    while (completed < n) {
        int min_priority = 9999;
        idx = -1;

        for (int i = 0; i < n; i++) {
            if (p[i].at <= time && p[i].rt > 0 && p[i].priority < min_priority) {
                min_priority = p[i].priority;
                idx = i;
            }
        }

        if (idx != -1) {
            if (p[idx].rt == p[idx].bt)
                p[idx].start = time;

            p[idx].rt--;
            timeline[time] = p[idx].pid;

            if (p[idx].rt == 0) {
                p[idx].ct = time + 1;
                p[idx].tat = p[idx].ct - p[idx].at;
                p[idx].completed = true;
                completed++;
            }
        } else {
            timeline[time] = 0; // CPU idle
        }
        time++;
    }

    printTable(p, n);
    ganttChart(timeline, time);
}

int main() {
    Process p[MAX];
    int n, choice;

    printf("Enter number of processes: ");
    scanf("%d", &n);

    inputProcesses(p, n);

    printf("\nChoose Scheduling Type:\n1. Priority Non-Preemptive\n2. Priority Preemptive\nEnter choice: ");
    scanf("%d", &choice);

    if (choice == 1) {
        priorityNonPreemptive(p, n);
    } else if (choice == 2) {
        priorityPreemptive(p, n);
    } else {
        printf("Invalid choice.\n");
    }

    return 0;
}
