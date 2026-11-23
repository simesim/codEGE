free = [0] * slots
accepted = 0
for start, end in requests:
    for i in range(slots):
        if free[i] <= start:
            free[i] = end
            accepted += 1
            break
print(accepted)
