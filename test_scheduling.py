"""
Test cases for CPU Scheduling Algorithms
========================================

This module contains comprehensive test cases for all four scheduling algorithms.
"""

from cpu_scheduling import (
    CPUScheduler, Process, 
    FCFSScheduler, SJFScheduler, 
    PreemptiveSJFScheduler, RoundRobinScheduler
)
import unittest


class TestCPUScheduling(unittest.TestCase):
    """Test cases for CPU scheduling algorithms"""
    
    def setUp(self):
        """Set up test processes"""
        self.processes = [
            Process(1, 0, 8),   # P1: arrives at 0, needs 8 time units
            Process(2, 1, 4),   # P2: arrives at 1, needs 4 time units
            Process(3, 2, 2),   # P3: arrives at 2, needs 2 time units
            Process(4, 3, 1),   # P4: arrives at 3, needs 1 time unit
            Process(5, 4, 6),   # P5: arrives at 4, needs 6 time units
        ]
        self.scheduler = CPUScheduler(self.processes)
    
    def test_fcfs(self):
        """Test First Come First Serve algorithm"""
        timeline = self.scheduler.fcfs()
        
        # Check that all processes are completed
        self.assertEqual(len(timeline), len(self.processes))
        
        # Check that processes are executed in arrival order
        expected_order = [1, 2, 3, 4, 5]
        actual_order = [pid for pid, _, _ in timeline]
        self.assertEqual(actual_order, expected_order)
        
        # Check completion times
        self.assertEqual(self.processes[0].completion_time, 8)   # P1
        self.assertEqual(self.processes[1].completion_time, 12)  # P2
        self.assertEqual(self.processes[2].completion_time, 14)  # P3
        self.assertEqual(self.processes[3].completion_time, 15)  # P4
        self.assertEqual(self.processes[4].completion_time, 21)  # P5
    
    def test_sjf(self):
        """Test Shortest Job First algorithm"""
        timeline = self.scheduler.sjf()
        
        # Check that all processes are completed
        self.assertEqual(len(timeline), len(self.processes))
        
        # Check that shortest jobs are executed first
        # Expected order: P1 (arrives at 0), P4 (arrives at 3, shortest), P3 (arrives at 2), P2 (arrives at 1), P5 (arrives at 4)
        # But P4 arrives after P1 starts, so: P1, P4, P3, P2, P5
        expected_order = [1, 4, 3, 2, 5]
        actual_order = [pid for pid, _, _ in timeline]
        self.assertEqual(actual_order, expected_order)
    
    def test_preemptive_sjf(self):
        """Test Preemptive SJF algorithm"""
        timeline = self.scheduler.preemptive_sjf()
        
        # Check that all processes are completed
        self.assertEqual(len(timeline), len(self.processes))
        
        # In preemptive SJF, shorter jobs should preempt longer ones
        # This is harder to test precisely due to the nature of preemption
        # We just verify all processes complete
        completed_pids = set(pid for pid, _, _ in timeline)
        expected_pids = set(p.pid for p in self.processes)
        self.assertEqual(completed_pids, expected_pids)
    
    def test_round_robin(self):
        """Test Round Robin algorithm"""
        timeline = self.scheduler.round_robin(time_quantum=2)
        
        # Check that all processes are completed
        self.assertEqual(len(timeline), len(self.processes))
        
        # In Round Robin, processes should be executed in a cyclic manner
        # This is harder to test precisely, so we verify all processes complete
        completed_pids = set(pid for pid, _, _ in timeline)
        expected_pids = set(p.pid for p in self.processes)
        self.assertEqual(completed_pids, expected_pids)
    
    def test_metrics_calculation(self):
        """Test that metrics are calculated correctly"""
        self.scheduler.fcfs()
        
        # Test turnaround time calculation
        for process in self.processes:
            expected_tat = process.completion_time - process.arrival_time
            self.assertEqual(process.turnaround_time, expected_tat)
            
            expected_wt = process.turnaround_time - process.burst_time
            self.assertEqual(process.waiting_time, expected_wt)
    
    def test_edge_cases(self):
        """Test edge cases"""
        # Test with single process
        single_process = [Process(1, 0, 5)]
        single_scheduler = CPUScheduler(single_process)
        
        timeline = single_scheduler.fcfs()
        self.assertEqual(len(timeline), 1)
        self.assertEqual(timeline[0][0], 1)  # Process ID
        
        # Test with processes arriving at same time
        same_time_processes = [
            Process(1, 0, 3),
            Process(2, 0, 1),
            Process(3, 0, 2)
        ]
        same_time_scheduler = CPUScheduler(same_time_processes)
        
        # In FCFS, they should execute in order of creation
        timeline = same_time_scheduler.fcfs()
        expected_order = [1, 2, 3]
        actual_order = [pid for pid, _, _ in timeline]
        self.assertEqual(actual_order, expected_order)
    
    def test_individual_classes(self):
        """Test individual scheduler classes"""
        processes = [
            Process(1, 0, 8),
            Process(2, 1, 4),
            Process(3, 2, 2),
        ]
        
        # Test FCFS class
        fcfs_scheduler = FCFSScheduler(processes)
        fcfs_timeline = fcfs_scheduler.schedule()
        self.assertEqual(len(fcfs_timeline), 3)
        self.assertEqual(fcfs_scheduler.algorithm_name, "FCFS")
        
        # Test SJF class
        sjf_scheduler = SJFScheduler(processes)
        sjf_timeline = sjf_scheduler.schedule()
        self.assertEqual(len(sjf_timeline), 3)
        self.assertEqual(sjf_scheduler.algorithm_name, "SJF")
        
        # Test Preemptive SJF class
        preemptive_sjf_scheduler = PreemptiveSJFScheduler(processes)
        preemptive_sjf_timeline = preemptive_sjf_scheduler.schedule()
        self.assertEqual(len(preemptive_sjf_timeline), 3)
        self.assertEqual(preemptive_sjf_scheduler.algorithm_name, "Preemptive SJF")
        
        # Test Round Robin class
        round_robin_scheduler = RoundRobinScheduler(processes, time_quantum=2)
        round_robin_timeline = round_robin_scheduler.schedule()
        self.assertEqual(len(round_robin_timeline), 3)
        self.assertEqual(round_robin_scheduler.algorithm_name, "Round Robin")
        self.assertEqual(round_robin_scheduler.time_quantum, 2)
    
    def test_polymorphism(self):
        """Test polymorphism with base class"""
        processes = [Process(1, 0, 5), Process(2, 1, 3)]
        
        schedulers = [
            FCFSScheduler(processes),
            SJFScheduler(processes),
            PreemptiveSJFScheduler(processes),
            RoundRobinScheduler(processes, time_quantum=1)
        ]
        
        # All schedulers should have the same interface
        for scheduler in schedulers:
            timeline = scheduler.schedule()
            self.assertIsInstance(timeline, list)
            self.assertEqual(len(timeline), 2)
            
            metrics = scheduler.calculate_metrics()
            self.assertEqual(len(metrics), 3)  # TAT, WT, RT
            
            # Test that all metrics are non-negative
            for metric in metrics:
                self.assertGreaterEqual(metric, 0)


def run_performance_test():
    """Run performance comparison test"""
    print("\n" + "="*60)
    print("PERFORMANCE COMPARISON TEST")
    print("="*60)
    
    # Create test processes
    processes = [
        Process(1, 0, 8),
        Process(2, 1, 4),
        Process(3, 2, 2),
        Process(4, 3, 1),
        Process(5, 4, 6),
        Process(6, 5, 3),
        Process(7, 6, 5),
        Process(8, 7, 2),
    ]
    
    scheduler = CPUScheduler(processes)
    results = scheduler.compare_algorithms(time_quantum=3)
    
    # Find best algorithm for each metric
    best_tat = min(results.items(), key=lambda x: x[1]['avg_tat'])
    best_wt = min(results.items(), key=lambda x: x[1]['avg_wt'])
    best_rt = min(results.items(), key=lambda x: x[1]['avg_rt'])
    
    print(f"\nBEST PERFORMANCE:")
    print(f"Lowest Average Turnaround Time: {best_tat[0]} ({best_tat[1]['avg_tat']:.2f})")
    print(f"Lowest Average Waiting Time: {best_wt[0]} ({best_wt[1]['avg_wt']:.2f})")
    print(f"Lowest Average Response Time: {best_rt[0]} ({best_rt[1]['avg_rt']:.2f})")


if __name__ == "__main__":
    # Run unit tests
    print("Running unit tests...")
    unittest.main(argv=[''], exit=False, verbosity=2)
    
    # Run performance test
    run_performance_test()
