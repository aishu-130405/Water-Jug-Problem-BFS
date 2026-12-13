# Water Jug Problem Using BFS

## 1. Introduction
The Water Jug Problem is a classic Artificial Intelligence problem that demonstrates State Space Search using two containers with fixed capacities.

The objective is to obtain an exact quantity of water using a sequence of valid operations.

## 2. Problem Description
- Jug A Capacity: 4 Litres
- Jug B Capacity: 3 Litres
- Target Quantity: 2 Litres
- Initial State: (0, 0)
- Goal State: Either jug contains exactly 2 litres.

## 3. State Representation
Each state is represented as (A, B), where:
- A represents the water in Jug A.
- B represents the water in Jug B.

## 4. Possible Operations
1. Fill Jug A.
2. Fill Jug B.
3. Empty Jug A.
4. Empty Jug B.
5. Pour water from Jug A to Jug B.
6. Pour water from Jug B to Jug A.

## 5. Algorithm Used
Breadth-First Search (BFS).

### BFS Steps
1. Initialize both jugs with zero water.
2. Insert the initial state into a queue.
3. Remove the first state from the queue.
4. Check whether the target quantity is reached.
5. Generate all possible next states.
6. Add unvisited states to the queue.
7. Repeat until the goal is found.
8. Display the solution path.

## 6. Solution Path

| Step | State | Operation |
|---|---|---|
| 1 | (0,0) | Initial state |
| 2 | (4,0) | Fill Jug A |
| 3 | (1,3) | Pour A into B |
| 4 | (1,0) | Empty Jug B |
| 5 | (0,1) | Pour A into B |
| 6 | (4,1) | Fill Jug A |
| 7 | (2,3) | Pour A into B |

**Goal Achieved: Jug A contains exactly 2 litres.**

## 7. Technologies Used
- Python
- Collections module
- Breadth-First Search
- State Space Search

## 8. Complexity Analysis
- Time Complexity: O(V + E)
- Space Complexity: O(V)

Where V represents the number of states and E represents the number of transitions.

## 9. Result
The Water Jug Problem was successfully implemented using Python and BFS. The program explores possible states and finds the sequence of operations required to obtain exactly 2 litres of water.

## 10. Conclusion
BFS provides an effective method for solving the Water Jug Problem by exploring states systematically and finding a shortest solution path.

## How to Run
```bash
python water_jug.py
```
