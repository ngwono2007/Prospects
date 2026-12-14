# Prospect v0.1 - a text-based football career sim
# Chunk 1: stats + game loop skeleton

# --- Player stats ---
stats = {
    "energy": 100,
    "talent": 10,
    "grades": 50,
    "money": 20,
}

DAYS_TOTAL = 7

print("=== PROSPECT v0.1 ===")
print("A week in the life of a young footballer.")
print()

# --- Main game loop: one iteration = one day ---
for day in range(1, DAYS_TOTAL + 1):
    print(f"--- Day {day} of {DAYS_TOTAL} ---")
    print(f"Energy: {stats['energy']} | Talent: {stats['talent']} | "
          f"Grades: {stats['grades']} | Money: {stats['money']}")
    print()

    # Chunk 3 will replace this with real choices
    print("[actions will go here]")
    print()

print("=== End of week ===")