"""
Example of using individual scheduling algorithm classes
=======================================================

This file demonstrates how to use each scheduling algorithm class separately.
"""

from cpu_scheduling import (
    Process, 
    FCFSScheduler, 
    SJFScheduler, 
    PreemptiveSJFScheduler, 
    RoundRobinScheduler,
    CPUScheduler
)


def individual_usage_example():
    """Demonstrates individual usage of each algorithm class"""
    
    print("=" * 70)
    print("INDIVIDUAL CLASS USAGE EXAMPLE")
    print("=" * 70)
    
    # Create example processes
    processes = [
        Process(1, 0, 8),   # P1: arrives at 0, needs 8 units
        Process(2, 1, 4),   # P2: arrives at 1, needs 4 units
        Process(3, 2, 2),   # P3: arrives at 2, needs 2 units
        Process(4, 3, 1),   # P4: arrives at 3, needs 1 unit
        Process(5, 4, 6),   # P5: arrives at 4, needs 6 units
    ]
    
    print("Input processes:")
    for p in processes:
        print(f"P{p.pid}: Arrives at {p.arrival_time}, Needs {p.burst_time} units")
    
    # 1. FCFS (First Come First Serve)
    print("\n" + "="*50)
    print("1. FCFS (First Come First Serve)")
    print("="*50)
    
    fcfs_scheduler = FCFSScheduler(processes)
    fcfs_timeline = fcfs_scheduler.schedule()
    fcfs_scheduler.print_results("FCFS", fcfs_timeline)
    
    # 2. SJF (Shortest Job First)
    print("\n" + "="*50)
    print("2. SJF (Shortest Job First)")
    print("="*50)
    
    sjf_scheduler = SJFScheduler(processes)
    sjf_timeline = sjf_scheduler.schedule()
    sjf_scheduler.print_results("SJF", sjf_timeline)
    
    # 3. Preemptive SJF
    print("\n" + "="*50)
    print("3. Preemptive SJF (Shortest Remaining Time First)")
    print("="*50)
    
    preemptive_sjf_scheduler = PreemptiveSJFScheduler(processes)
    preemptive_sjf_timeline = preemptive_sjf_scheduler.schedule()
    preemptive_sjf_scheduler.print_results("Preemptive SJF", preemptive_sjf_timeline)
    
    # 4. Round Robin
    print("\n" + "="*50)
    print("4. Round Robin (Time Quantum = 2)")
    print("="*50)
    
    round_robin_scheduler = RoundRobinScheduler(processes, time_quantum=2)
    round_robin_timeline = round_robin_scheduler.schedule()
    round_robin_scheduler.print_results("Round Robin", round_robin_timeline)


def individual_comparison_example():
    """Demonstrates how to compare algorithms using individual classes"""
    
    print("\n" + "=" * 70)
    print("INDIVIDUAL CLASSES COMPARISON")
    print("=" * 70)
    
    # Create processes
    processes = [
        Process(1, 0, 8),
        Process(2, 1, 4),
        Process(3, 2, 2),
        Process(4, 3, 1),
        Process(5, 4, 6),
    ]
    
    # Create instances of each scheduler
    schedulers = [
        ("FCFS", FCFSScheduler(processes)),
        ("SJF", SJFScheduler(processes)),
        ("Preemptive SJF", PreemptiveSJFScheduler(processes)),
        ("Round Robin", RoundRobinScheduler(processes, time_quantum=2))
    ]
    
    results = {}
    
    # Execute each algorithm
    for name, scheduler in schedulers:
        timeline = scheduler.schedule()
        avg_tat, avg_wt, avg_rt = scheduler.calculate_metrics()
        
        results[name] = {
            'avg_tat': avg_tat,
            'avg_wt': avg_wt,
            'avg_rt': avg_rt,
            'timeline': timeline
        }
    
    # Show comparative summary
    print(f"\n{'='*80}")
    print("COMPARATIVE SUMMARY")
    print(f"{'='*80}")
    print(f"{'Algorithm':<15} {'Avg TAT':<10} {'Avg WT':<10} {'Avg RT':<10}")
    print("-" * 50)
    
    for name, metrics in results.items():
        print(f"{name:<15} {metrics['avg_tat']:<10.2f} {metrics['avg_wt']:<10.2f} {metrics['avg_rt']:<10.2f}")
    
    # Find the best algorithm for each metric
    best_tat = min(results.items(), key=lambda x: x[1]['avg_tat'])
    best_wt = min(results.items(), key=lambda x: x[1]['avg_wt'])
    best_rt = min(results.items(), key=lambda x: x[1]['avg_rt'])
    
    print(f"\nBEST RESULTS:")
    print(f"Best Turnaround Time: {best_tat[0]} ({best_tat[1]['avg_tat']:.2f})")
    print(f"Best Waiting Time: {best_wt[0]} ({best_wt[1]['avg_wt']:.2f})")
    print(f"Best Response Time: {best_rt[0]} ({best_rt[1]['avg_rt']:.2f})")


def polymorphism_example():
    """Demonstrates the use of polymorphism with base classes"""
    
    print("\n" + "=" * 70)
    print("POLYMORPHISM EXAMPLE")
    print("=" * 70)
    
    # Create processes
    processes = [
        Process(1, 0, 5),
        Process(2, 1, 3),
        Process(3, 2, 1),
    ]
    
    # Create list of schedulers (polymorphism)
    schedulers = [
        FCFSScheduler(processes),
        SJFScheduler(processes),
        PreemptiveSJFScheduler(processes),
        RoundRobinScheduler(processes, time_quantum=1)
    ]
    
    print("Executing all algorithms using polymorphism:")
    print("-" * 60)
    
    for i, scheduler in enumerate(schedulers, 1):
        print(f"\n{i}. {scheduler.algorithm_name}:")
        timeline = scheduler.schedule()
        avg_tat, avg_wt, avg_rt = scheduler.calculate_metrics()
        
        print(f"   Timeline: {timeline}")
        print(f"   Avg TAT: {avg_tat:.2f}, Avg WT: {avg_wt:.2f}, Avg RT: {avg_rt:.2f}")


def advanced_usage_example():
    """Demonstrates advanced usage with different configurations"""
    
    print("\n" + "=" * 70)
    print("ADVANCED USAGE EXAMPLE")
    print("=" * 70)
    
    # Create more complex processes
    processes = [
        Process(1, 0, 10),
        Process(2, 2, 5),
        Process(3, 4, 2),
        Process(4, 6, 8),
        Process(5, 8, 1),
    ]
    
    print("Complex processes:")
    for p in processes:
        print(f"P{p.pid}: Arrives at {p.arrival_time}, Needs {p.burst_time} units")
    
    # Test Round Robin with different time quantums
    print("\nComparing Round Robin with different time quantums:")
    print("-" * 60)
    
    time_quantums = [1, 2, 3, 5]
    
    for tq in time_quantums:
        rr_scheduler = RoundRobinScheduler(processes, time_quantum=tq)
        timeline = rr_scheduler.schedule()
        avg_tat, avg_wt, avg_rt = rr_scheduler.calculate_metrics()
        
        print(f"Time Quantum {tq}: TAT={avg_tat:.2f}, WT={avg_wt:.2f}, RT={avg_rt:.2f}")
    
    # Test with different process sets
    print("\nTesting with different process sets:")
    print("-" * 60)
    
    # Short processes
    short_processes = [Process(i, i, 1) for i in range(1, 6)]
    print("\nShort processes (all 1 unit):")
    
    fcfs_short = FCFSScheduler(short_processes)
    fcfs_timeline = fcfs_short.schedule()
    avg_tat, avg_wt, avg_rt = fcfs_short.calculate_metrics()
    print(f"FCFS: TAT={avg_tat:.2f}, WT={avg_wt:.2f}, RT={avg_rt:.2f}")
    
    # Long processes
    long_processes = [Process(i, i*2, 10) for i in range(1, 4)]
    print("\nLong processes (all 10 units):")
    
    sjf_long = SJFScheduler(long_processes)
    sjf_timeline = sjf_long.schedule()
    avg_tat, avg_wt, avg_rt = sjf_long.calculate_metrics()
    print(f"SJF: TAT={avg_tat:.2f}, WT={avg_wt:.2f}, RT={avg_rt:.2f}")


def main():
    """Main function that executes all examples"""
    
    print("CPU SCHEDULING ALGORITHMS DEMONSTRATION")
    print("Implementation with individual classes")
    print("=" * 70)
    
    # Execute examples
    individual_usage_example()
    individual_comparison_example()
    polymorphism_example()
    advanced_usage_example()
    
    print("\n" + "=" * 70)
    print("DEMONSTRATION COMPLETED")
    print("=" * 70)


if __name__ == "__main__":
    main()
