
# Compound Interest Calculator

# Principal
while True:
    try:
        principal = float(input("\nEnter initial investment: $"))

        if principal < 100:
            print('Initial investment cannot be less than 100')
        else:
            break

    except ValueError:
        print('Invalid input! Please enter a valid number.')

# Rate
while True:
    try:
        rate = float(input("\nEnter annual interest rate (%): "))

        if not (rate >= 0 and rate <= 100):
            print('Annual interest should be 0% - 100%')
        else:
            break

    except ValueError:
        print('Invalid input! Please enter a valid number.')

# Freq
freq = input("\n[A] Annually | [B] Semiannually | [C] Quarterly | [D] Monthly\nEnter compounding frequency: ").lower()

while not (freq == 'a' or freq == 'b' or freq == 'c' or freq == 'd'):
    print('Invalid option!')
    freq = input("\n[A] Annually | [B] Semiannually | [C] Quarterly | [D] Monthly\nEnter compounding frequency: ").lower()

frequency = {
    'a': 'Annually',
    'b': 'Semiannually',
    'c': 'Quarterly',
    'd': 'Monthly'
}

formatted_frequency = frequency[freq]

if freq == 'a':
    freq = 1
elif freq == 'b':
    freq = 2
elif freq == 'c':
    freq = 4
elif freq == 'd':
    freq = 12

# Time
while True:
    try:
        time = int(input("\nEnter investment duration (years): "))

        if time <= 0:
            print('Invalid value!')
        else:
            break

    except ValueError:
        print('Invalid input! Please enter a valid number.')

# Main Calculation
final_amount = pow((1 + (rate / 100) / freq), freq * time) * principal

# Formatting
labels = [
    "Final Amount:",
    "Initial Investment:",
    "Total Interest Earned:",
    "Investment Duration:",
    "Compounding Frequency:"
]

amounts = [
    f"{final_amount:,.2f}",
    f"{principal:,.2f}",
    f"{final_amount - principal:,.2f}"
]

formatted_time = f"{time} {'years' if time > 1 else 'year'}"

# Get the longest label and value lengths
max_label_length = max(len(label) for label in labels)
max_amount_length = max(len(amount) for amount in amounts)
max_value_length = max(
    max_amount_length + 2,
    len(formatted_time),
    len(formatted_frequency)
)

# Output
print()
for label, amount in zip(labels[:3], amounts):
    print(f"{label:<{max_label_length}} $ {amount:>{max_amount_length}}")

print(f"{labels[3]:<{max_label_length}} {formatted_time:>{max_value_length}}")
print(f"{labels[4]:<{max_label_length}} {formatted_frequency:>{max_value_length}}")
