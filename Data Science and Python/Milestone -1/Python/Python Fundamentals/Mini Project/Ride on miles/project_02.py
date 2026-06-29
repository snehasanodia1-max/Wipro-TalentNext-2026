# Project 2: Calculate operating costs for PBLApp cloud server
# Hosting cost: $0.51 per hour for one server

cost_per_hour = 0.51
hours_per_day = 24
days_per_week = 7
days_per_month = 30
budget = 918

cost_per_day = cost_per_hour * hours_per_day
cost_per_week = cost_per_day * days_per_week
cost_per_month = cost_per_day * days_per_month
days_with_budget = budget / cost_per_day

print(f"Cost to operate one server per day: ${cost_per_day:.2f}")
print(f"Cost to operate one server per week: ${cost_per_week:.2f}")
print(f"Cost to operate one server per month: ${cost_per_month:.2f}")
print(f"Days you can operate one server with ${budget}: {int(days_with_budget)}")
