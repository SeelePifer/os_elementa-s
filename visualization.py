"""
Visualization module for CPU Scheduling Algorithms
=================================================

This module provides visualization capabilities for the CPU scheduling algorithms.
"""

from cpu_scheduling import CPUScheduler, Process
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Rectangle
import numpy as np


class SchedulingVisualizer:
    """Class for visualizing CPU scheduling algorithms"""
    
    def __init__(self, scheduler: CPUScheduler):
        self.scheduler = scheduler
        self.colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', 
                      '#DDA0DD', '#98D8C8', '#F7DC6F', '#BB8FCE', '#85C1E9']
    
    def create_gantt_chart(self, algorithm_name: str, timeline: list, save_path: str = None):
        """Create a Gantt chart for the scheduling timeline"""
        if not timeline:
            print("No timeline data to visualize")
            return
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Calculate total time
        max_time = max(end for _, _, end in timeline)
        
        # Create timeline
        y_pos = 0
        process_positions = {}
        
        for i, (pid, start, end) in enumerate(timeline):
            if pid not in process_positions:
                process_positions[pid] = y_pos
                y_pos += 1
            
            # Create rectangle for this process execution
            width = end - start
            height = 0.8
            y_bottom = process_positions[pid] - height/2
            
            # Choose color based on process ID
            color = self.colors[pid % len(self.colors)]
            
            rect = Rectangle((start, y_bottom), width, height, 
                           facecolor=color, edgecolor='black', linewidth=1)
            ax.add_patch(rect)
            
            # Add process label
            ax.text(start + width/2, y_bottom + height/2, f'P{pid}', 
                   ha='center', va='center', fontweight='bold')
        
        # Set up the plot
        ax.set_xlim(0, max_time + 1)
        ax.set_ylim(-0.5, len(process_positions) - 0.5)
        ax.set_xlabel('Time')
        ax.set_ylabel('Processes')
        ax.set_title(f'{algorithm_name} Scheduling - Gantt Chart')
        
        # Add grid
        ax.grid(True, axis='x', alpha=0.3)
        
        # Set y-axis labels
        ax.set_yticks(range(len(process_positions)))
        ax.set_yticklabels([f'P{pid}' for pid in sorted(process_positions.keys())])
        
        # Add time markers
        for i in range(0, max_time + 1, max(1, max_time // 10)):
            ax.axvline(x=i, color='gray', linestyle='--', alpha=0.5)
            ax.text(i, -0.3, str(i), ha='center', va='top', fontsize=8)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Gantt chart saved to {save_path}")
        
        plt.show()
    
    def compare_algorithms_visualization(self, time_quantum: int = 2, save_path: str = None):
        """Create a comprehensive comparison visualization"""
        algorithms = [
            ("FCFS", self.scheduler.fcfs),
            ("SJF", self.scheduler.sjf),
            ("Preemptive SJF", self.scheduler.preemptive_sjf),
            ("Round Robin", lambda: self.scheduler.round_robin(time_quantum))
        ]
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        axes = axes.flatten()
        
        for i, (name, algorithm) in enumerate(algorithms):
            timeline = algorithm()
            ax = axes[i]
            
            # Create Gantt chart for this algorithm
            max_time = max(end for _, _, end in timeline) if timeline else 0
            process_positions = {}
            y_pos = 0
            
            for pid, start, end in timeline:
                if pid not in process_positions:
                    process_positions[pid] = y_pos
                    y_pos += 1
                
                width = end - start
                height = 0.8
                y_bottom = process_positions[pid] - height/2
                
                color = self.colors[pid % len(self.colors)]
                rect = Rectangle((start, y_bottom), width, height, 
                               facecolor=color, edgecolor='black', linewidth=1)
                ax.add_patch(rect)
                
                # Add process label
                ax.text(start + width/2, y_bottom + height/2, f'P{pid}', 
                       ha='center', va='center', fontweight='bold', fontsize=8)
            
            # Set up subplot
            ax.set_xlim(0, max_time + 1)
            ax.set_ylim(-0.5, len(process_positions) - 0.5)
            ax.set_title(f'{name} Scheduling', fontsize=12, fontweight='bold')
            ax.set_xlabel('Time')
            ax.set_ylabel('Processes')
            ax.grid(True, axis='x', alpha=0.3)
            
            # Set y-axis labels
            if process_positions:
                ax.set_yticks(range(len(process_positions)))
                ax.set_yticklabels([f'P{pid}' for pid in sorted(process_positions.keys())])
        
        plt.suptitle('CPU Scheduling Algorithms Comparison', fontsize=16, fontweight='bold')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Comparison chart saved to {save_path}")
        
        plt.show()
    
    def create_metrics_comparison(self, time_quantum: int = 2, save_path: str = None):
        """Create a bar chart comparing metrics across algorithms"""
        algorithms = [
            ("FCFS", self.scheduler.fcfs),
            ("SJF", self.scheduler.sjf),
            ("Preemptive SJF", self.scheduler.preemptive_sjf),
            ("Round Robin", lambda: self.scheduler.round_robin(time_quantum))
        ]
        
        algorithm_names = []
        avg_tat = []
        avg_wt = []
        avg_rt = []
        
        for name, algorithm in algorithms:
            algorithm()
            avg_tat_val, avg_wt_val, avg_rt_val = self.scheduler.calculate_metrics()
            
            algorithm_names.append(name)
            avg_tat.append(avg_tat_val)
            avg_wt.append(avg_wt_val)
            avg_rt.append(avg_rt_val)
        
        # Create bar chart
        fig, ax = plt.subplots(figsize=(12, 8))
        
        x = np.arange(len(algorithm_names))
        width = 0.25
        
        bars1 = ax.bar(x - width, avg_tat, width, label='Avg Turnaround Time', color='#FF6B6B')
        bars2 = ax.bar(x, avg_wt, width, label='Avg Waiting Time', color='#4ECDC4')
        bars3 = ax.bar(x + width, avg_rt, width, label='Avg Response Time', color='#45B7D1')
        
        ax.set_xlabel('Scheduling Algorithm')
        ax.set_ylabel('Time Units')
        ax.set_title('CPU Scheduling Algorithms - Performance Metrics Comparison')
        ax.set_xticks(x)
        ax.set_xticklabels(algorithm_names)
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        # Add value labels on bars
        def add_value_labels(bars):
            for bar in bars:
                height = bar.get_height()
                ax.annotate(f'{height:.2f}',
                           xy=(bar.get_x() + bar.get_width() / 2, height),
                           xytext=(0, 3),  # 3 points vertical offset
                           textcoords="offset points",
                           ha='center', va='bottom', fontsize=9)
        
        add_value_labels(bars1)
        add_value_labels(bars2)
        add_value_labels(bars3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Metrics comparison saved to {save_path}")
        
        plt.show()
    
    def create_process_timeline(self, save_path: str = None):
        """Create a detailed process timeline showing arrival, execution, and completion"""
        # Use FCFS as example
        timeline = self.scheduler.fcfs()
        
        fig, ax = plt.subplots(figsize=(14, 8))
        
        # Create timeline for each process
        y_pos = 0
        for process in self.scheduler.processes:
            # Arrival time
            ax.arrow(process.arrival_time, y_pos, 0, 0.3, head_width=0.1, 
                    head_length=0.1, fc='green', ec='green', label='Arrival' if y_pos == 0 else "")
            
            # Execution time
            start_time = process.arrival_time
            if y_pos > 0:  # Account for previous processes
                prev_process = self.scheduler.processes[y_pos - 1]
                start_time = max(process.arrival_time, prev_process.completion_time)
            
            # Draw execution bar
            width = process.burst_time
            rect = Rectangle((start_time, y_pos - 0.1), width, 0.2, 
                           facecolor=self.colors[process.pid % len(self.colors)], 
                           edgecolor='black', linewidth=1)
            ax.add_patch(rect)
            
            # Completion time
            ax.arrow(process.completion_time, y_pos, 0, -0.3, head_width=0.1, 
                    head_length=0.1, fc='red', ec='red', label='Completion' if y_pos == 0 else "")
            
            # Add labels
            ax.text(process.arrival_time, y_pos + 0.4, f'P{process.pid} Arrives', 
                   ha='center', va='bottom', fontsize=9)
            ax.text(process.completion_time, y_pos - 0.4, f'P{process.pid} Completes', 
                   ha='center', va='top', fontsize=9)
            
            y_pos += 1
        
        # Set up the plot
        max_time = max(p.completion_time for p in self.scheduler.processes)
        ax.set_xlim(0, max_time + 1)
        ax.set_ylim(-0.5, len(self.scheduler.processes) - 0.5)
        ax.set_xlabel('Time')
        ax.set_ylabel('Processes')
        ax.set_title('Process Timeline - FCFS Scheduling')
        ax.grid(True, alpha=0.3)
        
        # Set y-axis labels
        ax.set_yticks(range(len(self.scheduler.processes)))
        ax.set_yticklabels([f'P{p.pid}' for p in self.scheduler.processes])
        
        # Add legend
        ax.legend(['Arrival', 'Completion'], loc='upper right')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Process timeline saved to {save_path}")
        
        plt.show()


def main():
    """Main function to demonstrate visualization capabilities"""
    # Create sample processes
    processes = [
        Process(1, 0, 8),
        Process(2, 1, 4),
        Process(3, 2, 2),
        Process(4, 3, 1),
        Process(5, 4, 6),
    ]
    
    # Create scheduler and visualizer
    scheduler = CPUScheduler(processes)
    visualizer = SchedulingVisualizer(scheduler)
    
    print("Creating visualizations...")
    
    # Create individual Gantt charts
    algorithms = [
        ("FCFS", scheduler.fcfs),
        ("SJF", scheduler.sjf),
        ("Preemptive SJF", scheduler.preemptive_sjf),
        ("Round Robin", lambda: scheduler.round_robin(2))
    ]
    
    for name, algorithm in algorithms:
        timeline = algorithm()
        visualizer.create_gantt_chart(name, timeline, f"{name.lower().replace(' ', '_')}_gantt.png")
    
    # Create comparison visualization
    visualizer.compare_algorithms_visualization(2, "algorithms_comparison.png")
    
    # Create metrics comparison
    visualizer.create_metrics_comparison(2, "metrics_comparison.png")
    
    # Create process timeline
    visualizer.create_process_timeline("process_timeline.png")
    
    print("All visualizations created successfully!")


if __name__ == "__main__":
    main()
