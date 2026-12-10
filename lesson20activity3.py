n = int(input("Enter Any n(5,10 or 50): "))
input(" Single Loop: Runs once per Item. Press Enter to Run.")
for i in range(n):
    pass
print("n = ",n," No of steps: ",n," -> 0(n) linear time")
input("Double Loop: Runs n x n times. Press Enter To Run")
for i in range(n):
    for j in range(n):
        pass
print("n = ",n," Steps = ",n*n," -> 0(n^2) quadratic time")
input("Rule: Count the loops. Press Enter")
print("0 loops -> 0(1) 1 loop -> 0(n) 2 loops -> 0(n^2)")
