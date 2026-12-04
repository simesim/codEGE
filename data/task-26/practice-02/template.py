events.sort(key=lambda item: (item[1], item[0]))
selected = []
last_finish = -1
for start, finish in events:
    if start >= last_finish:
        selected.append((start, finish))
        last_finish = finish
print(len(selected), selected[-1][1] if selected else -1)
