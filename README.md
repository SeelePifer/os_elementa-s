# CPU Scheduling Algorithms Implementation

This project implements four fundamental CPU scheduling algorithms with comprehensive testing and visualization capabilities.

## Algorithms Implemented

1. **FCFS (First Come First Serve)** - Non-preemptive
2. **SJF (Shortest Job First)** - Non-preemptive
3. **Preemptive SJF (Shortest Remaining Time First)** - Preemptive
4. **Round Robin** - Preemptive with time quantum

## Features

- ✅ Complete implementation of all four algorithms
- ✅ Comprehensive metrics calculation (Turnaround Time, Waiting Time, Response Time)
- ✅ Detailed timeline visualization with Gantt charts
- ✅ Performance comparison across algorithms
- ✅ Unit tests for all algorithms
- ✅ Interactive examples and demonstrations

## Files Structure

```
├── cpu_scheduling.py              # Main implementation with individual classes
├── test_scheduling.py             # Unit tests and performance tests
├── visualization.py               # Visualization and plotting capabilities
├── example_individual_classes.py  # Examples using individual classes
├── demo.py                        # Interactive demonstration script
├── requirements.txt               # Python dependencies
└── README.md                     # This file
```

## Installation

1. Clone or download the project files
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

#### Using the Main CPUScheduler Class

```python
from cpu_scheduling import CPUScheduler, Process

# Create processes
processes = [
    Process(1, 0, 8),   # PID=1, Arrival=0, Burst=8
    Process(2, 1, 4),   # PID=2, Arrival=1, Burst=4
    Process(3, 2, 2),   # PID=3, Arrival=2, Burst=2
    Process(4, 3, 1),   # PID=4, Arrival=3, Burst=1
    Process(5, 4, 6),   # PID=5, Arrival=4, Burst=6
]

# Create scheduler
scheduler = CPUScheduler(processes)

# Run FCFS algorithm
timeline = scheduler.fcfs()
scheduler.print_results("FCFS", timeline)

# Compare all algorithms
scheduler.compare_algorithms(time_quantum=2)
```

#### Using Individual Algorithm Classes

```python
from cpu_scheduling import (
    Process, FCFSScheduler, SJFScheduler,
    PreemptiveSJFScheduler, RoundRobinScheduler
)

# Create processes
processes = [
    Process(1, 0, 8),
    Process(2, 1, 4),
    Process(3, 2, 2),
]

# Use individual schedulers
fcfs_scheduler = FCFSScheduler(processes)
fcfs_timeline = fcfs_scheduler.schedule()
fcfs_scheduler.print_results("FCFS", fcfs_timeline)

# Round Robin with custom time quantum
rr_scheduler = RoundRobinScheduler(processes, time_quantum=3)
rr_timeline = rr_scheduler.schedule()
rr_scheduler.print_results("Round Robin", rr_timeline)
```

#### Using Polymorphism

```python
from cpu_scheduling import (
    Process, FCFSScheduler, SJFScheduler,
    PreemptiveSJFScheduler, RoundRobinScheduler
)

processes = [Process(1, 0, 5), Process(2, 1, 3)]

# All schedulers implement the same interface
schedulers = [
    FCFSScheduler(processes),
    SJFScheduler(processes),
    PreemptiveSJFScheduler(processes),
    RoundRobinScheduler(processes, time_quantum=1)
]

# Use polymorphism
for scheduler in schedulers:
    timeline = scheduler.schedule()
    avg_tat, avg_wt, avg_rt = scheduler.calculate_metrics()
    print(f"{scheduler.algorithm_name}: TAT={avg_tat:.2f}")
```

### Running Tests

```bash
python test_scheduling.py
```

### Running Examples

```bash
# Run individual classes example
python example_individual_classes.py

# Run interactive demo
python demo.py
```

### Creating Visualizations

```python
from visualization import SchedulingVisualizer

# Create visualizer
visualizer = SchedulingVisualizer(scheduler)

# Create Gantt chart
timeline = scheduler.fcfs()
visualizer.create_gantt_chart("FCFS", timeline)

# Compare all algorithms
visualizer.compare_algorithms_visualization(time_quantum=2)

# Create metrics comparison
visualizer.create_metrics_comparison(time_quantum=2)
```

## Architecture

### Class Hierarchy

The implementation follows an object-oriented design with a clear class hierarchy:

```
BaseScheduler (Abstract Base Class)
├── FCFSScheduler
├── SJFScheduler
├── PreemptiveSJFScheduler
└── RoundRobinScheduler

CPUScheduler (Main Management Class)
├── Contains instances of all individual schedulers
├── Provides unified interface for all algorithms
└── Handles comparison and result printing
```

### Key Design Principles

- **Single Responsibility**: Each scheduler class handles only one algorithm
- **Open/Closed**: Easy to add new algorithms by extending BaseScheduler
- **Polymorphism**: All schedulers implement the same interface
- **Composition**: CPUScheduler composes individual schedulers
- **Abstraction**: BaseScheduler defines common functionality

### Benefits of Individual Classes

1. **Modularity**: Each algorithm is self-contained
2. **Testability**: Easy to test individual algorithms in isolation
3. **Extensibility**: Simple to add new scheduling algorithms
4. **Maintainability**: Changes to one algorithm don't affect others
5. **Reusability**: Individual schedulers can be used independently

## Algorithm Details

### 1. FCFS (First Come First Serve)

- **Type**: Non-preemptive
- **Selection**: Processes are executed in arrival order
- **Advantages**: Simple, fair, no starvation
- **Disadvantages**: Poor performance with varying burst times

### 2. SJF (Shortest Job First)

- **Type**: Non-preemptive
- **Selection**: Process with shortest burst time is selected
- **Advantages**: Optimal average waiting time
- **Disadvantages**: Can cause starvation, requires knowledge of burst times

### 3. Preemptive SJF (SRTF)

- **Type**: Preemptive
- **Selection**: Process with shortest remaining time is selected
- **Advantages**: Better response time than non-preemptive SJF
- **Disadvantages**: Overhead due to context switching

### 4. Round Robin

- **Type**: Preemptive
- **Selection**: Processes are executed in circular order with time quantum
- **Advantages**: Fair, good response time, no starvation
- **Disadvantages**: Performance depends on time quantum choice

## Metrics Explained

- **Turnaround Time**: Time from process arrival to completion
- **Waiting Time**: Time spent waiting in ready queue
- **Response Time**: Time from arrival to first CPU allocation

## Example Output

```
============================================================
FCFS Scheduling Results
============================================================

PID   AT   BT   CT   TAT  WT   RT
----------------------------------------
1     0    8    8    8    0    0
2     1    4    12   11   7    7
3     2    2    14   12   10   10
4     3    1    15   12   11   11
5     4    6    21   17   11   11

Average Turnaround Time: 12.00
Average Waiting Time: 7.80
Average Response Time: 7.80
```

## Performance Comparison

The implementation includes comprehensive performance testing that compares all algorithms across different metrics. Generally:

- **FCFS**: Simple but often suboptimal
- **SJF**: Best average waiting time but can starve long processes
- **Preemptive SJF**: Good balance of performance and responsiveness
- **Round Robin**: Fair and predictable, good for interactive systems

## Contributing

Feel free to extend this implementation with additional algorithms like:

- Priority Scheduling
- Multilevel Queue Scheduling
- Multilevel Feedback Queue Scheduling

## License

This project is open source and available under the MIT License.
