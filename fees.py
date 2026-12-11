# Copperleaf Community Garden - season plot fees (invented data)

RATE_PER_M2 = 2.50
WATER_FEE = 15.00
VOLUNTEER_DISCOUNT = 0.20

# plot, member, size in m2, volunteer
PLOTS = [
  ("A1", "Okafor", 20, False),
  ("A2", "Lindqvist", 12, True),
  ("B1", "Moreau", 30, False),
  ("B2", "Tanaka", 16, True),
  ("C1", "Abara", 24, False),
]

def plot_fee(plot):
  fee = plot[2] * RATE_PER_M2 + WATER_FEE
  if plot[3]:
    fee = fee * (1 - VOLUNTEER_DISCOUNT)
  return round(fee, 2)

def total_fees(plots):
  return round(sum(plot_fee(p) for p in plots), 2)
