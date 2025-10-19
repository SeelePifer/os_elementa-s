"""
CPU Scheduling Algorithms Implementation
=======================================

This module implements four CPU scheduling algorithms:
1. FCFS (First Come First Serve)
2. SJF (Shortest Job First) - Non-preemptive
3. Preemptive SJF (Shortest Remaining Time First)
4. Round Robin

Author: Luis Taddey
"""

from dataclasses import dataclass
from typing import List, Tuple
import heapq
from collections import deque
from abc import ABC, abstractmethod


@dataclass
class Process:
    """Represents a process with its properties"""
    pid: int
    arrival_time: int
    burst_time: int
    remaining_time: int = None
    completion_time: int = 0
    turnaround_time: int = 0
    waiting_time: int = 0
    response_time: int = -1  # -1 means not yet responded
    
    def __post_init__(self):
        if self.remaining_time is None:
            self.remaining_time = self.burst_time


class BaseScheduler(ABC):
    """Base class for all CPU scheduling algorithms"""
    
    def __init__(self, processes: List[Process]):
        self.processes = processes.copy()
        self.original_processes = processes.copy()
    
    def reset_processes(self):
        """Reset processes to their original state"""
        for process in self.processes:
            process.remaining_time = process.burst_time
            process.completion_time = 0
            process.turnaround_time = 0
            process.waiting_time = 0
            process.response_time = -1
    
    def calculate_metrics(self) -> Tuple[float, float, float]:
        """Calculate average turnaround time, waiting time, and response time"""
        total_turnaround = sum(p.turnaround_time for p in self.processes)
        total_waiting = sum(p.waiting_time for p in self.processes)
        total_response = sum(p.response_time for p in self.processes)
        
        n = len(self.processes)
        return (
            total_turnaround / n,
            total_waiting / n,
            total_response / n
        )
    
    @abstractmethod
    def schedule(self) -> List[Tuple[int, int, int]]:
        """
        Execute the scheduling algorithm
        Returns: List of (process_id, start_time, end_time) tuples
        """
        pass
    
    def print_results(self, algorithm_name: str, timeline: List[Tuple[int, int, int]]):
        """Print detailed results for an algorithm"""
        print(f"\n{'='*60}")
        print(f"{algorithm_name} Scheduling Results")
        print(f"{'='*60}")
        
        # Print process details
        print(f"\n{'PID':<5} {'AT':<4} {'BT':<4} {'CT':<4} {'TAT':<4} {'WT':<4} {'RT':<4}")
        print("-" * 40)
        
        for process in self.processes:
            print(f"{process.pid:<5} {process.arrival_time:<4} {process.burst_time:<4} "
                  f"{process.completion_time:<4} {process.turnaround_time:<4} "
                  f"{process.waiting_time:<4} {process.response_time:<4}")
        
        # Calculate and print averages
        avg_tat, avg_wt, avg_rt = self.calculate_metrics()
        print(f"\nAverage Turnaround Time: {avg_tat:.2f}")
        print(f"Average Waiting Time: {avg_wt:.2f}")
        print(f"Average Response Time: {avg_rt:.2f}")
        
        # Print timeline
        print(f"\nTimeline:")
        for pid, start, end in timeline:
            print(f"P{pid}: {start}-{end}")


class FCFSScheduler(BaseScheduler):
    """First Come First Serve Scheduling Algorithm"""
    
    def __init__(self, processes: List[Process]):
        super().__init__(processes)
        self.algorithm_name = "FCFS"
    
    def schedule(self) -> List[Tuple[int, int, int]]:
        """
        First Come First Serve Scheduling
        Returns: List of (process_id, start_time, end_time) tuples
        """
        self.reset_processes()
        
        # Sort processes by arrival time
        sorted_processes = sorted(self.processes, key=lambda x: x.arrival_time)
        timeline = []
        current_time = 0
        
        for process in sorted_processes:
            # Wait if process hasn't arrived yet
            if current_time < process.arrival_time:
                current_time = process.arrival_time
            
            # Set response time (first time CPU is allocated)
            if process.response_time == -1:
                process.response_time = current_time - process.arrival_time
            
            # Execute process
            start_time = current_time
            current_time += process.burst_time
            end_time = current_time
            
            # Update process metrics
            process.completion_time = end_time
            process.turnaround_time = process.completion_time - process.arrival_time
            process.waiting_time = process.turnaround_time - process.burst_time
            
            timeline.append((process.pid, start_time, end_time))
        
        return timeline


class SJFScheduler(BaseScheduler):
    """Shortest Job First (Non-preemptive) Scheduling Algorithm"""
    
    def __init__(self, processes: List[Process]):
        super().__init__(processes)
        self.algorithm_name = "SJF"
    
    def schedule(self) -> List[Tuple[int, int, int]]:
        """
        Shortest Job First (Non-preemptive) Scheduling
        Returns: List of (process_id, start_time, end_time) tuples
        """
        self.reset_processes()
        
        timeline = []
        current_time = 0
        completed = set()
        
        while len(completed) < len(self.processes):
            # Find processes that have arrived and not completed
            available = [
                p for p in self.processes 
                if p.arrival_time <= current_time and p.pid not in completed
            ]
            
            if not available:
                # No processes available, advance time
                current_time = min(p.arrival_time for p in self.processes if p.pid not in completed)
                continue
            
            # Select process with shortest burst time
            selected = min(available, key=lambda x: x.burst_time)
            
            # Set response time
            if selected.response_time == -1:
                selected.response_time = current_time - selected.arrival_time
            
            # Execute process
            start_time = current_time
            current_time += selected.burst_time
            end_time = current_time
            
            # Update process metrics
            selected.completion_time = end_time
            selected.turnaround_time = selected.completion_time - selected.arrival_time
            selected.waiting_time = selected.turnaround_time - selected.burst_time
            
            timeline.append((selected.pid, start_time, end_time))
            completed.add(selected.pid)
        
        return timeline


class PreemptiveSJFScheduler(BaseScheduler):
    """Preemptive SJF (Shortest Remaining Time First) Scheduling Algorithm"""
    
    def __init__(self, processes: List[Process]):
        super().__init__(processes)
        self.algorithm_name = "Preemptive SJF"
    
    def schedule(self) -> List[Tuple[int, int, int]]:
        """
        Preemptive SJF (Shortest Remaining Time First) Scheduling
        Returns: List of (process_id, start_time, end_time) tuples
        """
        self.reset_processes()
        
        timeline = []
        current_time = 0
        completed = set()
        current_process = None
        process_start_time = None
        
        # Priority queue: (remaining_time, arrival_time, process)
        ready_queue = []
        
        while len(completed) < len(self.processes):
            # Add newly arrived processes to ready queue
            for process in self.processes:
                if (process.arrival_time == current_time and 
                    process.pid not in completed and 
                    process not in [p[2] for p in ready_queue]):
                    heapq.heappush(ready_queue, (process.remaining_time, process.arrival_time, process))
            
            # If current process is completed, add it to timeline
            if current_process and current_process.remaining_time == 0:
                timeline.append((current_process.pid, process_start_time, current_time))
                current_process.completion_time = current_time
                current_process.turnaround_time = current_process.completion_time - current_process.arrival_time
                current_process.waiting_time = current_process.turnaround_time - current_process.burst_time
                completed.add(current_process.pid)
                current_process = None
                process_start_time = None
            
            # Select next process if no current process or preemption needed
            if ready_queue and (not current_process or 
                               (ready_queue[0][0] < current_process.remaining_time)):
                
                # If switching processes, add current process back to queue
                if current_process and current_process.remaining_time > 0:
                    heapq.heappush(ready_queue, (current_process.remaining_time, current_process.arrival_time, current_process))
                
                # Get next process from queue
                _, _, current_process = heapq.heappop(ready_queue)
                
                # Set response time if first time
                if current_process.response_time == -1:
                    current_process.response_time = current_time - current_process.arrival_time
                
                process_start_time = current_time
            
            # Execute current process for 1 time unit
            if current_process:
                current_process.remaining_time -= 1
            
            current_time += 1
        
        return timeline


class RoundRobinScheduler(BaseScheduler):
    """Round Robin Scheduling Algorithm"""
    
    def __init__(self, processes: List[Process], time_quantum: int = 2):
        super().__init__(processes)
        self.time_quantum = time_quantum
        self.algorithm_name = "Round Robin"
    
    def schedule(self) -> List[Tuple[int, int, int]]:
        """
        Round Robin Scheduling
        Returns: List of (process_id, start_time, end_time) tuples
        """
        self.reset_processes()
        
        timeline = []
        current_time = 0
        ready_queue = deque()
        completed = set()
        current_process = None
        remaining_quantum = 0
        process_start_time = None
        
        # Sort processes by arrival time for initial processing
        sorted_processes = sorted(self.processes, key=lambda x: x.arrival_time)
        process_index = 0
        
        while len(completed) < len(self.processes):
            # Add newly arrived processes to ready queue
            while (process_index < len(sorted_processes) and 
                   sorted_processes[process_index].arrival_time <= current_time):
                process = sorted_processes[process_index]
                if process.pid not in completed:
                    ready_queue.append(process)
                process_index += 1
            
            # If current process is completed, add it to timeline
            if current_process and current_process.remaining_time == 0:
                timeline.append((current_process.pid, process_start_time, current_time))
                current_process.completion_time = current_time
                current_process.turnaround_time = current_process.completion_time - current_process.arrival_time
                current_process.waiting_time = current_process.turnaround_time - current_process.burst_time
                completed.add(current_process.pid)
                current_process = None
                remaining_quantum = 0
                process_start_time = None
            
            # If no current process or quantum expired, get next process
            if (not current_process or remaining_quantum == 0) and ready_queue:
                # If current process still has work, add it back to queue
                if current_process and current_process.remaining_time > 0:
                    ready_queue.append(current_process)
                
                # Get next process from queue
                current_process = ready_queue.popleft()
                remaining_quantum = self.time_quantum
                
                # Set response time if first time
                if current_process.response_time == -1:
                    current_process.response_time = current_time - current_process.arrival_time
                
                process_start_time = current_time
            
            # Execute current process for 1 time unit
            if current_process:
                current_process.remaining_time -= 1
                remaining_quantum -= 1
            
            current_time += 1
        
        return timeline


class CPUScheduler:
    """Main class for CPU scheduling algorithms management"""
    
    def __init__(self, processes: List[Process]):
        self.processes = processes.copy()
        self.original_processes = processes.copy()
        
        # Initialize all schedulers
        self.fcfs_scheduler = FCFSScheduler(processes)
        self.sjf_scheduler = SJFScheduler(processes)
        self.preemptive_sjf_scheduler = PreemptiveSJFScheduler(processes)
        self.round_robin_scheduler = RoundRobinScheduler(processes)
    
    def fcfs(self) -> List[Tuple[int, int, int]]:
        """Execute FCFS scheduling"""
        return self.fcfs_scheduler.schedule()
    
    def sjf(self) -> List[Tuple[int, int, int]]:
        """Execute SJF scheduling"""
        return self.sjf_scheduler.schedule()
    
    def preemptive_sjf(self) -> List[Tuple[int, int, int]]:
        """Execute Preemptive SJF scheduling"""
        return self.preemptive_sjf_scheduler.schedule()
    
    def round_robin(self, time_quantum: int = 2) -> List[Tuple[int, int, int]]:
        """Execute Round Robin scheduling"""
        self.round_robin_scheduler.time_quantum = time_quantum
        return self.round_robin_scheduler.schedule()
    
    def print_results(self, algorithm_name: str, timeline: List[Tuple[int, int, int]]):
        """Print detailed results for an algorithm"""
        print(f"\n{'='*60}")
        print(f"{algorithm_name} Scheduling Results")
        print(f"{'='*60}")
        
        # Print process details
        print(f"\n{'PID':<5} {'AT':<4} {'BT':<4} {'CT':<4} {'TAT':<4} {'WT':<4} {'RT':<4}")
        print("-" * 40)
        
        for process in self.processes:
            print(f"{process.pid:<5} {process.arrival_time:<4} {process.burst_time:<4} "
                  f"{process.completion_time:<4} {process.turnaround_time:<4} "
                  f"{process.waiting_time:<4} {process.response_time:<4}")
        
        # Calculate and print averages
        avg_tat, avg_wt, avg_rt = self.calculate_metrics()
        print(f"\nAverage Turnaround Time: {avg_tat:.2f}")
        print(f"Average Waiting Time: {avg_wt:.2f}")
        print(f"Average Response Time: {avg_rt:.2f}")
        
        # Print timeline
        print(f"\nTimeline:")
        for pid, start, end in timeline:
            print(f"P{pid}: {start}-{end}")
    
    def calculate_metrics(self) -> Tuple[float, float, float]:
        """Calculate average turnaround time, waiting time, and response time"""
        total_turnaround = sum(p.turnaround_time for p in self.processes)
        total_waiting = sum(p.waiting_time for p in self.processes)
        total_response = sum(p.response_time for p in self.processes)
        
        n = len(self.processes)
        return (
            total_turnaround / n,
            total_waiting / n,
            total_response / n
        )
    
    def compare_algorithms(self, time_quantum: int = 2):
        """Compare all four algorithms"""
        print("CPU Scheduling Algorithms Comparison")
        print("=" * 50)
        
        algorithms = [
            ("FCFS", self.fcfs),
            ("SJF", self.sjf),
            ("Preemptive SJF", self.preemptive_sjf),
            ("Round Robin", lambda: self.round_robin(time_quantum))
        ]
        
        results = {}
        
        for name, algorithm in algorithms:
            timeline = algorithm()
            avg_tat, avg_wt, avg_rt = self.calculate_metrics()
            results[name] = {
                'avg_tat': avg_tat,
                'avg_wt': avg_wt,
                'avg_rt': avg_rt,
                'timeline': timeline
            }
            self.print_results(name, timeline)
        
        # Summary comparison
        print(f"\n{'='*80}")
        print("SUMMARY COMPARISON")
        print(f"{'='*80}")
        print(f"{'Algorithm':<15} {'Avg TAT':<10} {'Avg WT':<10} {'Avg RT':<10}")
        print("-" * 50)
        
        for name, metrics in results.items():
            print(f"{name:<15} {metrics['avg_tat']:<10.2f} {metrics['avg_wt']:<10.2f} {metrics['avg_rt']:<10.2f}")
        
        return results


def create_sample_processes() -> List[Process]:
    """Create sample processes for testing"""
    return [
        Process(1, 0, 8),   # P1: arrives at 0, needs 8 time units
        Process(2, 1, 4),   # P2: arrives at 1, needs 4 time units
        Process(3, 2, 2),   # P3: arrives at 2, needs 2 time units
        Process(4, 3, 1),   # P4: arrives at 3, needs 1 time unit
        Process(5, 4, 6),   # P5: arrives at 4, needs 6 time units
    ]


def main():
    """Main function to demonstrate the scheduling algorithms"""
    # Create sample processes
    processes = create_sample_processes()
    
    # Create scheduler
    scheduler = CPUScheduler(processes)
    
    # Compare all algorithms
    scheduler.compare_algorithms(time_quantum=2)


if __name__ == "__main__":
    main()
