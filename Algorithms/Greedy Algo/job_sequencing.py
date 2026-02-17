def job_sequencing(jobs):
    # jobs = [(job_id, deadline, profit)]
    jobs.sort(key=lambda x: x[2], reverse=True)

    max_deadline = max(job[1] for job in jobs)
    slots = [-1] * max_deadline

    total_profit = 0

    for job in jobs:
        for d in range(job[1] - 1, -1, -1):
            if slots[d] == -1:
                slots[d] = job[0]
                total_profit += job[2]
                break

    return slots, total_profit


# Example
jobs = [
    ('A', 2, 100),
    ('B', 1, 19),
    ('C', 2, 27),
    ('D', 1, 25),
    ('E', 3, 15)
]

print(job_sequencing(jobs))
