def greedy_knapsack(weights, values, capacity):
  """
  Solves the knapsack problem using the greedy algorithm.

  Args:
    weights: A list of item weights.
    values: A list of item values.
    capacity: The maximum weight capacity of the knapsack.

  Returns:
    The maximum total value that can be obtained.
  """

  n = len(weights)
  items = [(v/w, w, v) for w, v in zip(weights, values)]
  items.sort(reverse=True)

  total_value = 0
  for ratio, weight, value in items:
    if weight <= capacity:
      total_value += value
      capacity -= weight
    else:
      fraction = capacity / weight
      total_value += fraction * value
      break

  return total_value

# Example usage:
weights = [10, 20, 30]
values = [60, 100, 120]
capacity = 50

print("Maximum value:", greedy_knapsack(weights, values, capacity))