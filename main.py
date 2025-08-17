import matplotlib.pyplot as plt

points = [
    (1, 8.2),
    (2, 11.1),
    (3, 14.0),
    (4, 17.4),
    (5, 19.9),
    (6, 23.2),
    (7, 25.8),
    (8, 29.1),
    (9, 32.0),
    (10, 34.6),
]


def calculate_y(x, m, k):
    y = m * x + k
    return y


def calculate_mse(m, k, points):
    error_squared = 0
    for axis in points:
        x, y = axis
        pred_y = calculate_y(x, m, k)
        error_squared += (pred_y - y) ** 2
    return error_squared / len(points)


def grid_search():
    optimal_m = 0
    optimal_k = 0
    optimal_mse = float("inf")
    for m in range(0, 100):
        for k in range(0, 100):
            mse = calculate_mse(m, k, points)
            if mse < optimal_mse:
                optimal_mse = mse
                optimal_m = m
                optimal_k = k

    return optimal_m, optimal_k


for axis in points:
    x, y = axis
    plt.scatter(x, y)

m, k = grid_search()

x = 12  # Testing

pred_y = calculate_y(x, m, k)

plt.plot([0, x], [0, pred_y])
plt.show()
