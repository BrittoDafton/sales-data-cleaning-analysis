channel_profit = df.groupby("Sales Channel")["Total Profit"].agg(["sum", "mean", "count"])
print(channel_profit)