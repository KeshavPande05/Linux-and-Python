# Question 3
# Write a script to check if a given number, N, is prime or not.

# Answer from the notebook
def is_prime(N):
    if N <= 1:
        return False

    for i in range(2, N):
        if N % i == 0:
            return False
    return True

print(is_prime(27))
