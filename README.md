CPU Process Scheduling Algorithm Visualizer

An interactive web-based CPU scheduling simulator built using Python and Flask. It allows users to understand and visualize CPU scheduling algorithms through Gantt charts, execution traces, and scheduling performance metrics.

Overview

CPU scheduling is an important concept in Operating Systems. It determines the order in which processes are executed by the CPU.

This project provides an interactive interface where users can select a scheduling algorithm, enter process details, and simulate CPU execution. It also calculates important scheduling metrics to help compare algorithm performance.

Features

Multiple Scheduling Algorithms: Supports FCFS, SJF, and Round Robin.

Interactive Process Input: Add processes with custom arrival and burst times.

Dynamic Gantt Chart: Visual representation of CPU execution.

Step-by-Step Execution Trace: Understand how processes are scheduled.

Performance Metrics: Automatically calculates:

Completion Time (CT)

Turnaround Time (TAT)

Waiting Time (WT)

Average Turnaround Time

Average Waiting Time

Round Robin Configuration: Set a custom time quantum.

Algorithm Explanations: View descriptions, advantages, and limitations.

Scheduling Algorithms Implemented

1. First Come First Serve (FCFS)

Processes are executed in the order of their arrival.

Non-preemptive scheduling algorithm.

A process continues until its execution is completed.

2. Shortest Job First (SJF)

Selects the process with the shortest burst time among the processes that have arrived.

Non-preemptive scheduling algorithm.

Helps reduce average waiting time in suitable workloads.

3. Round Robin (RR)

Each process receives a fixed CPU time called a time quantum.

If a process is not completed within its time quantum, it is moved to the end of the ready queue.

Preemptive scheduling algorithm.

Technologies Used

Technology

Purpose

Python

Scheduling algorithm implementation

Flask

Backend web framework

HTML

Webpage structure

CSS

User interface styling

JavaScript

Interactive functionality and API requests

SVG

Gantt chart visualization

Project Structure

Process-Scheduling-Algorithm/
│
├── app.py
├── requirements.txt
│
├── static/
│   └── style.css
│
└── templates/
    └── index.html

Installation and Setup

Prerequisites

Python 3.x

pip

1. Clone the Repository

git clone https://github.com/arsh-siddiqui/Process-Scheduling-Algorithm-.git

2. Navigate to the Project Directory

cd Process-Scheduling-Algorithm-

3. Install Dependencies

pip install -r requirements.txt

4. Run the Application

python app.py

5. Open in Browser

Visit:

http://127.0.0.1:10000

How to Use

Open the application in your browser.

Select a scheduling algorithm: FCFS, SJF, or Round Robin.

Enter the number of processes.

Provide the arrival time and burst time for each process.

For Round Robin, enter the desired time quantum.

Click Run Simulation.

View the generated Gantt chart and execution trace.

Analyze completion time, turnaround time, waiting time, and average performance metrics.

Scheduling Formulas

Completion Time (CT)

The time at which a process finishes execution.

Turnaround Time (TAT)

TAT = Completion Time - Arrival Time

Waiting Time (WT)

WT = Turnaround Time - Burst Time

Average Waiting Time

Average WT = Total Waiting Time / Number of Processes

Average Turnaround Time

Average TAT = Total Turnaround Time / Number of Processes

Learning Outcomes

Understanding CPU scheduling concepts in Operating Systems.

Implementing scheduling algorithms using Python.

Understanding preemptive and non-preemptive scheduling.

Visualizing process execution using Gantt charts.

Calculating and comparing CPU scheduling performance metrics.

Building an interactive web application using Flask.

Future Improvements

Add Priority Scheduling.

Add Shortest Remaining Time First (SRTF).

Add additional scheduling performance comparisons.

Improve input validation and error handling.

Add downloadable simulation results.

Author

Arsh Siddiqui

GitHub: @arsh-siddiqui

⭐ If you find this project useful, consider giving the repository a star!
