import random
import time


operators = ["+", "-", "*"]
min_operand = 3
max_operand = 12
max_problems = 10

def generate_problem():
    left = random.randint(min_operand, max_operand)
    right = random.randint(min_operand, max_operand)
    operator = random.choice(operators)
    expr = str(left) + operator + str(right)
    answer = eval(expr)
    return expr, answer

input("Press Enter to start:")
print("---------------------")

start_time = time.time()

for i in range(max_problems):
    expr, answer = generate_problem()
    while True:
        ans = input(f"Problem {i+1}: {expr} = ")
        if ans == str(answer):
            break
    
end_time = time.time()
total_time = end_time - start_time

print("---------------------")
print(f"Nice work! You finished it in {total_time:.2f}s")
