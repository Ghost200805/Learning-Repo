import numpy as np

# ==========================================
# 1. CREATING NUMPY ARRAYS
# ==========================================

a = np.array([10, 20, 30, 40, 50])
b = np.array([[1, 2, 3], [4, 5, 6]])

print("1. ARRAY CREATION")
print(np.zeros((2, 3)))          # Array filled with zeros
print(np.ones((2, 3)))           # Array filled with ones
print(np.full((2, 3), 7))        # Array filled with 7
print(np.arange(1, 11))          # Numbers from 1 to 10
print(np.linspace(1, 10, 5))     # 5 equally spaced values
print(np.eye(3))                 # Identity matrix
print(np.empty((2, 2)))          # Uninitialized array


# ==========================================
# 2. ARRAY PROPERTIES
# ==========================================

print("\n2. ARRAY PROPERTIES")
print(a.ndim)                    # Number of dimensions
print(b.shape)                   # Rows and columns
print(b.size)                    # Total elements
print(b.dtype)                   # Data type
print(b.itemsize)                # Bytes per element
print(b.nbytes)                  # Total memory usage
print(b.T)                       # Transpose


# ==========================================
# 3. MATHEMATICAL FUNCTIONS
# ==========================================

print("\n3. MATHEMATICAL FUNCTIONS")
print(np.sum(a))                 # Sum
print(np.mean(a))                # Average
print(np.median(a))              # Median
print(np.std(a))                 # Standard deviation
print(np.var(a))                 # Variance
print(np.min(a))                 # Minimum
print(np.max(a))                 # Maximum
print(np.argmin(a))              # Index of minimum
print(np.argmax(a))              # Index of maximum
print(np.prod(a))                # Product
print(np.ptp(a))                 # Range
print(np.percentile(a, 25))      # 25th percentile


# ==========================================
# 4. MATHEMATICAL OPERATIONS
# ==========================================

x = np.array([10, 20, 30])
y = np.array([2, 4, 5])

print("\n4. MATHEMATICAL OPERATIONS")
print(np.add(x, y))              # Addition
print(np.subtract(x, y))         # Subtraction
print(np.multiply(x, y))         # Multiplication
print(np.divide(x, y))           # Division
print(np.power(x, 2))            # Power
print(np.mod(x, y))              # Remainder
print(np.sqrt(x))                # Square root
print(np.square(x))              # Square
print(np.abs([-10, -20, 30]))    # Absolute values
print(np.round([2.345, 4.678], 2)) # Round values


# ==========================================
# 5. INDEXING AND SLICING
# ==========================================

print("\n5. INDEXING AND SLICING")
print(a[0])                      # First element
print(a[-1])                     # Last element
print(a[1:4])                    # Elements from index 1 to 3
print(a[:3])                     # First three elements
print(a[2:])                     # From index 2 onwards
print(a[::2])                    # Every second element
print(a[::-1])                   # Reverse array


# ==========================================
# 6. 2D ARRAY INDEXING
# ==========================================

print("\n6. 2D ARRAY INDEXING")
print(b[0, 0])                   # First row, first column
print(b[1, 2])                   # Second row, third column
print(b[0])                      # First row
print(b[:, 0])                   # First column
print(b[:, 1])                   # Second column
print(b[0:2, 1:3])               # Select rows and columns


# ==========================================
# 7. RESHAPING ARRAYS
# ==========================================

c = np.array([1, 2, 3, 4, 5, 6])

print("\n7. RESHAPING")
print(c.reshape(2, 3))           # 2 rows, 3 columns
print(c.reshape(3, 2))           # 3 rows, 2 columns
print(c.reshape(2, -1))          # Automatically determine columns
print(c.flatten())               # Flatten into 1D copy
print(c.ravel())                 # Flatten, often a view
print(c.reshape(-1))             # Convert into 1D
print(np.transpose(b))           # Transpose matrix


# ==========================================
# 8. JOINING ARRAYS
# ==========================================

print("\n8. JOINING ARRAYS")
print(np.concatenate((x, y)))    # Join arrays
print(np.stack((x, y)))          # Stack along a new axis
print(np.hstack((x, y)))         # Horizontal stacking
print(np.vstack((x, y)))         # Vertical stacking


# ==========================================
# 9. SPLITTING ARRAYS
# ==========================================

print("\n9. SPLITTING ARRAYS")
d = np.array([10, 20, 30, 40, 50, 60])
print(np.split(d, 3))            # Split into 3 equal parts
print(np.array_split(d, 4))      # Split into 4 parts
print(np.hsplit(b, 3))           # Horizontal split
print(np.vsplit(b, 2))           # Vertical split


# ==========================================
# 10. FILTERING AND CONDITIONS
# ==========================================

marks = np.array([10, 25, 30, 45, 50, 65])

print("\n10. FILTERING")
print(marks[marks > 30])         # Values greater than 30
print(marks[marks < 30])         # Values less than 30
print(marks[marks % 2 == 0])     # Even numbers
print(marks[marks % 2 != 0])     # Odd numbers
print(np.where(marks > 30))      # Indices where condition is true
print(np.where(marks > 30, "Pass", "Fail"))
print(np.all(marks > 0))         # Check if all are positive
print(np.any(marks > 50))        # Check if any is above 50
print(np.nonzero(marks))         # Indices of nonzero elements
print(np.argwhere(marks > 30))   # Indices satisfying condition


# ==========================================
# 11. SORTING AND UNIQUE VALUES
# ==========================================

e = np.array([50, 10, 40, 20, 30, 20])

print("\n11. SORTING")
print(np.sort(e))                # Ascending sort
print(np.sort(e)[::-1])          # Descending sort
print(np.argsort(e))             # Sorted indices
print(np.unique(e))              # Unique values
print(np.unique(e, return_counts=True)) # Unique values and counts


# ==========================================
# 12. STATISTICAL FUNCTIONS
# ==========================================

marks = np.array([45, 67, 89, 34, 90, 76, 55, 88, 92, 60])
attendance = np.array([50, 60, 70, 80, 90, 100, 55, 65, 75, 85])

print("\n12. STATISTICS")
print(np.mean(marks))            # Mean
print(np.median(marks))          # Median
print(np.std(marks))             # Standard deviation
print(np.var(marks))             # Variance
print(np.percentile(marks, 25))  # 25th percentile
print(np.percentile(marks, 75))  # 75th percentile
print(np.corrcoef(marks, attendance)) # Correlation matrix
print(np.average(marks))         # Weighted/unweighted average


# ==========================================
# 13. LINEAR ALGEBRA
# ==========================================

m1 = np.array([[1, 2], [3, 4]])
m2 = np.array([[5, 6], [7, 8]])

print("\n13. LINEAR ALGEBRA")
print(np.dot(m1, m2))            # Dot product
print(np.matmul(m1, m2))         # Matrix multiplication
print(m1 @ m2)                   # Matrix multiplication operator
print(np.linalg.det(m1))         # Determinant
print(np.linalg.inv(m1))         # Inverse
print(np.linalg.eig(m1))         # Eigenvalues and eigenvectors
print(np.linalg.matrix_rank(m1)) # Matrix rank
print(np.linalg.norm(m1))        # Matrix norm
print(np.trace(m1))              # Sum of diagonal elements
print(np.linalg.solve(m1, [5, 6])) # Solve linear equations


# ==========================================
# 14. TRIGONOMETRIC FUNCTIONS
# ==========================================

degrees = np.array([0, 30, 45, 60, 90])
radians = np.deg2rad(degrees)

print("\n14. TRIGONOMETRY")
print(np.sin(radians))           # Sine
print(np.cos(radians))           # Cosine
print(np.tan(radians))           # Tangent
print(np.rad2deg(radians))       # Radians to degrees
print(np.deg2rad(degrees))       # Degrees to radians


# ==========================================
# 15. OTHER USEFUL FUNCTIONS
# ==========================================

f = np.array([1, 2, 3, 4, 5])

print("\n15. OTHER FUNCTIONS")
print(np.copy(f))                # Copy array
print(np.append(f, 6))           # Append element
print(np.insert(f, 2, 100))      # Insert at index 2
print(np.delete(f, 2))           # Delete element at index 2
print(np.flip(f))                # Reverse array
print(np.roll(f, 2))             # Shift elements
print(np.clip(f, 2, 4))          # Limit values between 2 and 4
print(np.cumsum(f))              # Cumulative sum
print(np.cumprod(f))             # Cumulative product
print(np.diff(f))                # Difference between elements
print(np.isin(f, [2, 4]))        # Membership checking
print(np.isfinite(f))            # Check finite values
print(np.isnan(f))               # Check NaN values


# ==========================================
# 16. BROADCASTING
# ==========================================

a = np.array([[10, 20, 30],
              [40, 50, 60]])

print("\n16. BROADCASTING")
print(a + 10)                    # Add 10 to every element
print(a * 2)                     # Multiply every element by 2
print(a + np.array([1, 2, 3]))  # Add row-wise values


# ==========================================
# 17. AXIS OPERATIONS
# ==========================================

data = np.array([[10, 20, 30],
                 [40, 50, 60]])

print("\n17. AXIS OPERATIONS")
print(np.sum(data, axis=0))      # Column-wise sum
print(np.sum(data, axis=1))      # Row-wise sum
print(np.mean(data, axis=0))     # Column-wise mean
print(np.mean(data, axis=1))     # Row-wise mean
print(np.max(data, axis=0))      # Column-wise maximum
print(np.min(data, axis=1))      # Row-wise minimum


# ==========================================
# 18. DATA TYPE CONVERSION
# ==========================================

a = np.array([10.5, 20.7, 30.9])

print("\n18. DATA TYPE CONVERSION")
print(a.astype(int))             # Convert to integer
print(a.astype(str))             # Convert to string
print(a.astype(np.float32))      # Convert to float32


# ==========================================
# 19. MISSING VALUES
# ==========================================

data = np.array([10, 20, np.nan, 40, 50])

print("\n19. MISSING VALUES")
print(np.isnan(data))            # Identify missing values
print(np.nanmean(data))          # Mean ignoring NaN
print(np.nanmedian(data))        # Median ignoring NaN
print(np.nansum(data))           # Sum ignoring NaN
print(np.nanmax(data))           # Maximum ignoring NaN
print(np.nanmin(data))           # Minimum ignoring NaN


# ==========================================
# 20. PRACTICAL DATA ANALYSIS
# ==========================================

marks = np.array([45, 67, 89, 34, 90, 76, 55, 88, 92, 60])

print("\n20. STUDENT DATA ANALYSIS")
print("Total Marks:", np.sum(marks))
print("Average Marks:", np.mean(marks))
print("Median Marks:", np.median(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))
print("Standard Deviation:", np.std(marks))
print("Passed Students:", marks[marks >= 40])
print("Failed Students:", marks[marks < 40])
print("Above Average:", marks[marks > np.mean(marks)])
print("Sorted Marks:", np.sort(marks))
print("Top 3 Marks:", np.sort(marks)[-3:][::-1])
print("Pass Count:", np.sum(marks >= 40))
print("Fail Count:", np.sum(marks < 40))

print("\nNUMPY CHEAT SHEET COMPLETED!")