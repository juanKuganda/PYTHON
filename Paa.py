def greedy_knapsack(weights, values, capacity):
    # Calculate value/weight ratio for each item
    n = len(weights)
    items = [(values[i] / weights[i], weights[i], values[i]) for i in range(n)]

    # Sort items by value/weight ratio in descending order
    items.sort(reverse=True, key=lambda x: x[0])

    total_value = 0
    for ratio, weight, value in items:
        if capacity >= weight:  # If the bag has enough capacity, take the whole item
            total_value += value
            capacity -= weight
        else:  # If the bag doesn't have enough capacity, take a fraction of the item
            total_value += ratio * capacity
            break

    return total_value

# Example usage
weights = [10, 20, 30]
values = [60, 100, 120]
capacity = 30

print("Untung yang diperoleh dari tas dengan kapasitas", capacity, " adalah:",
      greedy_knapsack(weights, values, capacity))