"""
Demo script for CPU Scheduling Algorithms
========================================

This script demonstrates how to use the CPU scheduling implementation
with different examples and scenarios.
"""

from cpu_scheduling import CPUScheduler, Process
from visualization import SchedulingVisualizer


def demo_basic_usage():
    """Demonstrate basic usage of the scheduling algorithms"""
    print("=" * 60)
    print("BASIC USAGE DEMO")
    print("=" * 60)
    
    # Create sample processes
    processes = [
        Process(1, 0, 8),   # P1: arrives at 0, needs 8 time units
        Process(2, 1, 4),   # P2: arrives at 1, needs 4 time units
        Process(3, 2, 2),   # P3: arrives at 2, needs 2 time units
        Process(4, 3, 1),   # P4: arrives at 3, needs 1 time unit
        Process(5, 4, 6),   # P5: arrives at 4, needs 6 time units
    ]
    
    # Create scheduler
    scheduler = CPUScheduler(processes)
    
    # Run individual algorithms
    print("\n1. FCFS (First Come First Serve):")
    timeline = scheduler.fcfs()
    scheduler.print_results("FCFS", timeline)
    
    print("\n2. SJF (Shortest Job First):")
    timeline = scheduler.sjf()
    scheduler.print_results("SJF", timeline)
    
    print("\n3. Preemptive SJF:")
    timeline = scheduler.preemptive_sjf()
    scheduler.print_results("Preemptive SJF", timeline)
    
    print("\n4. Round Robin (time quantum = 2):")
    timeline = scheduler.round_robin(time_quantum=2)
    scheduler.print_results("Round Robin", timeline)


def demo_comparison():
    """Demonstrate algorithm comparison"""
    print("\n" + "=" * 60)
    print("ALGORITHM COMPARISON DEMO")
    print("=" * 60)
    
    # Create processes
    processes = [
        Process(1, 0, 8),
        Process(2, 1, 4),
        Process(3, 2, 2),
        Process(4, 3, 1),
        Process(5, 4, 6),
    ]
    
    scheduler = CPUScheduler(processes)
    
    # Compare all algorithms
    results = scheduler.compare_algorithms(time_quantum=2)
    
    return results


def demo_custom_scenario():
    """Demonstrate with a custom scenario"""
    print("\n" + "=" * 60)
    print("CUSTOM SCENARIO DEMO")
    print("=" * 60)
    
    # Create a scenario with processes arriving at different times
    processes = [
        Process(1, 0, 10),  # Long process arrives first
        Process(2, 2, 1),   # Short process arrives early
        Process(3, 4, 3),   # Medium process
        Process(4, 6, 1),   # Another short process
        Process(5, 8, 5),   # Medium process arrives late
    ]
    
    scheduler = CPUScheduler(processes)
    
    print("Processes:")
    for p in processes:
        print(f"P{p.pid}: Arrives at {p.arrival_time}, Needs {p.burst_time} time units")
    
    print("\nComparing algorithms for this scenario:")
    results = scheduler.compare_algorithms(time_quantum=2)
    
    return results


def demo_visualization():
    """Demonstrate visualization capabilities"""
    print("\n" + "=" * 60)
    print("VISUALIZATION DEMO")
    print("=" * 60)
    
    # Create processes
    processes = [
        Process(1, 0, 8),
        Process(2, 1, 4),
        Process(3, 2, 2),
        Process(4, 3, 1),
        Process(5, 4, 6),
    ]
    
    scheduler = CPUScheduler(processes)
    visualizer = SchedulingVisualizer(scheduler)
    
    print("Creating visualizations...")
    print("(Note: This requires matplotlib to be installed)")
    
    try:
        # Create individual Gantt charts
        print("\n1. Creating FCFS Gantt chart...")
        timeline = scheduler.fcfs()
        visualizer.create_gantt_chart("FCFS", timeline)
        
        print("\n2. Creating algorithm comparison chart...")
        visualizer.compare_algorithms_visualization(2)
        
        print("\n3. Creating metrics comparison chart...")
        visualizer.create_metrics_comparison(2)
        
        print("\nVisualizations created successfully!")
        
    except ImportError:
        print("Matplotlib not available. Install with: pip install matplotlib")
    except Exception as e:
        print(f"Error creating visualizations: {e}")


def demo_performance_analysis():
    """Demonstrate performance analysis"""
    print("\n" + "=" * 60)
    print("PERFORMANCE ANALYSIS DEMO")
    print("=" * 60)
    
    # Create a larger set of processes for analysis
    processes = [
        Process(1, 0, 8),
        Process(2, 1, 4),
        Process(3, 2, 2),
        Process(4, 3, 1),
        Process(5, 4, 6),
        Process(6, 5, 3),
        Process(7, 6, 5),
        Process(8, 7, 2),
        Process(9, 8, 4),
        Process(10, 9, 3),
    ]
    
    scheduler = CPUScheduler(processes)
    
    print("Analyzing performance with 10 processes...")
    results = scheduler.compare_algorithms(time_quantum=3)
    
    # Analyze results
    print("\nPerformance Analysis:")
    print("-" * 40)
    
    best_tat = min(results.items(), key=lambda x: x[1]['avg_tat'])
    best_wt = min(results.items(), key=lambda x: x[1]['avg_wt'])
    best_rt = min(results.items(), key=lambda x: x[1]['avg_rt'])
    
    print(f"Best Turnaround Time: {best_tat[0]} ({best_tat[1]['avg_tat']:.2f})")
    print(f"Best Waiting Time: {best_wt[0]} ({best_wt[1]['avg_wt']:.2f})")
    print(f"Best Response Time: {best_rt[0]} ({best_rt[1]['avg_rt']:.2f})")
    
    # Calculate efficiency
    total_burst = sum(p.burst_time for p in processes)
    total_time = max(p.completion_time for p in processes)
    efficiency = (total_burst / total_time) * 100
    
    print(f"\nSystem Efficiency: {efficiency:.1f}%")
    print(f"Total Burst Time: {total_burst}")
    print(f"Total Execution Time: {total_time}")


def main():
    """Main demo function"""
    print("CPU Scheduling Algorithms Demo")
    print("=" * 60)
    
    # Run all demos
    demo_basic_usage()
    demo_comparison()
    demo_custom_scenario()
    demo_performance_analysis()
    
    # Ask user if they want to see visualizations
    try:
        response = input("\nWould you like to see visualizations? (y/n): ").lower()
        if response == 'y':
            demo_visualization()
    except KeyboardInterrupt:
        print("\nDemo interrupted by user.")
    
    print("\n" + "=" * 60)
    print("Demo completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
