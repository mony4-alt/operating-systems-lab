#include <stdio.h>
#include <string.h>

#define MAX 100

struct Process {
    int id;
    int bt; // Burst Time
    int wt; // Waiting Time
    int tat; // Turnaround Time
    int remaining_bt;
};

void roundRobin(struct Process p[], int n, int quantum, int *total_wt, int *total_tat) {
    int time = 0, done;

    for (int i = 0; i < n; i++)
        p[i].remaining_bt = p[i].bt;

    do {
        done = 1;
        for (int i = 0; i < n; i++) {
            if (p[i].remaining_bt > 0) {
                done = 0;
                if (p[i].remaining_bt > quantum) {
                    time += quantum;
                    p[i].remaining_bt -= quantum;
                } else {
                    time += p[i].remaining_bt;
                    p[i].wt = time - p[i].bt;
                    p[i].remaining_bt = 0;
                    p[i].tat = p[i].wt + p[i].bt;
                    *total_wt += p[i].wt;
                    *total_tat += p[i].tat;
                }
            }
        }
    } while (!done);
}

void fcfs(struct Process p[], int n, int start_time, int *total_wt, int *total_tat) {
    int time = start_time;

    for (int i = 0; i < n; i++) {
        p[i].wt = time;
        p[i].tat = p[i].wt + p[i].bt;
        time += p[i].bt;

        *total_wt += p[i].wt;
        *total_tat += p[i].tat;
    }
}

int main() {
    int n, quantum;
    struct Process queue1[MAX], queue2[MAX];
    int n1 = 0, n2 = 0;

    printf("Enter total number of processes: ");
    scanf("%d", &n);

    printf("Enter time quantum for system processes (Round Robin): ");
    scanf("%d", &quantum);

    for (int i = 0; i < n; i++) {
        int prio;
        printf("\nProcess %d\n", i + 1);
        printf("Enter burst time: ");
        int bt;
        scanf("%d", &bt);

        printf("Enter priority (1 for System, 2 for User): ");
        scanf("%d", &prio);

        if (prio == 1) {
            queue1[n1].id = i + 1;
            queue1[n1].bt = bt;
            n1++;
        } else {
            queue2[n2].id = i + 1;
            queue2[n2].bt = bt;
            n2++;
        }
    }

    int total_wt = 0, total_tat = 0;
    printf("\n--- Executing System Processes (Queue 1: Round Robin) ---\n");
    roundRobin(queue1, n1, quantum, &total_wt, &total_tat);

    printf("\n--- Executing User Processes (Queue 2: FCFS) ---\n");
    fcfs(queue2, n2, total_tat, &total_wt, &total_tat); // Start after system processes

    printf("\n\n--- Final Output ---\n");

    printf("\nSystem Processes (Queue 1):\n");
    printf("PID\tBT\tWT\tTAT\n");
    for (int i = 0; i < n1; i++)
        printf("P%d\t%d\t%d\t%d\n", queue1[i].id, queue1[i].bt, queue1[i].wt, queue1[i].tat);

    printf("\nUser Processes (Queue 2):\n");
    printf("PID\tBT\tWT\tTAT\n");
    for (int i = 0; i < n2; i++)
        printf("P%d\t%d\t%d\t%d\n", queue2[i].id, queue2[i].bt, queue2[i].wt, queue2[i].tat);

    int total_processes = n1 + n2;
    printf("\nAverage Waiting Time = %.2f\n", (float)total_wt / total_processes);
    printf("Average Turnaround Time = %.2f\n", (float)total_tat / total_processes);

    return 0;
}
