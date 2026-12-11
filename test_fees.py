from fees import PLOTS, plot_fee, total_fees

assert len(PLOTS) == 5, "expected 5 plots"
a1 = plot_fee(PLOTS[0])
assert a1 == 65.0, f"A1 fee should be 65.00, got {a1:.2f}"
total = total_fees(PLOTS)
assert total == 330.0, f"total should be 330.00, got {total:.2f}"
print(f"COPPERLEAF CHECK PASSED: {len(PLOTS)} plots, total fees {total:.2f}")
