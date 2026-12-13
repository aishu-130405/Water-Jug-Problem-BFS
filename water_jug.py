
from collections import deque

def water_jug(capacity_a, capacity_b, target):

    initial_state = (0, 0)
    queue = deque([(initial_state, [])])
    visited = set()

    while queue:
        (a, b), path = queue.popleft()

        if (a, b) in visited:
            continue

        visited.add((a, b))
        path = path + [(a, b)]

        # Check goal state
        if a == target or b == target:
            print("Solution Found!")
            for state in path:
                print(state)
            return

        # Generate possible states
        next_states = [
            (capacity_a, b),  # Fill Jug A
            (a, capacity_b),  # Fill Jug B
            (0, b),            # Empty Jug A
            (a, 0),            # Empty Jug B
            (a - min(a, capacity_b-b),
             b + min(a, capacity_b-b)),  # A to B
            (a + min(b, capacity_a-a),
             b - min(b, capacity_a-a))   # B to A
        ]

        for state in next_states:
            if state not in visited:
                queue.append((state, path))

    print("No solution possible")


# Main program
water_jug(4, 3, 2)
