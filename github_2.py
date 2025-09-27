def generate_spiral(n):
    # Create an empty n x n matrix
    spiral = [[0] * n for _ in range(n)]

    # Define boundaries
    top, bottom = 0, n - 1
    left, right = 0, n - 1

    num = 1  # Start filling from 1

    while top <= bottom and left <= right:
        # Traverse from left to right
        for i in range(left, right + 1):
            spiral[top][i] = num
            num += 1
        top += 1

        # Traverse from top to bottom
        for i in range(top, bottom + 1):
            spiral[i][right] = num
            num += 1
        right -= 1

        # Traverse from right to left
        if top <= bottom:
            for i in range(right, left - 1, -1):
                spiral[bottom][i] = num
                num += 1
            bottom -= 1

        # Traverse from bottom to top
        if left <= right:
            for i in range(bottom, top - 1, -1):
                spiral[i][left] = num
                num += 1
            left += 1

    return spiral


# Function to print matrix neatly
def print_matrix(matrix):
    for row in matrix:
        print(" ".join(map(str, row)))


# Main Program
if __name__ == "__main__":
    n = int(input("Enter the size of the matrix (n >= 2): "))
    if n < 2:
        print("Size must be at least 2")
    else:
        result = generate_spiral(n)
        print("Spiral Matrix:")
        print_matrix(result)
