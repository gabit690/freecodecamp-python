class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description = ''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description = ''):
        if not self.check_funds(amount):
            return False
        self.ledger.append({'amount': -amount, 'description': description})
        return True
    
    def get_balance(self):
        return sum(operation['amount'] for operation in self.ledger)

    def transfer(self, amount, category):
        if self.withdraw(amount, f'Transfer to {category.name}'):
            category.deposit(amount, f'Transfer from {self.name}')
            return True
        return False

    def check_funds(self, amount):
        return self.get_balance() >= amount

    def __str__(self):
        entries = [f"{entry['description'][:23]:<23}{entry['amount']:>7.2f}" for entry in self.ledger]
        entries_string = "\n".join(entries)
        return f"""{self.name:*^30}
{entries_string}
Total: {self.get_balance():.2f}"""

def create_spend_chart(categories):

    names = [category.name for category in categories]
    spent = [-sum(entry['amount'] for entry in category.ledger if entry['amount'] < 0) for category in categories]
    total_withdrawals = sum(spent)
    percentages = [((category_spent * 10) // total_withdrawals) * 10 if total_withdrawals else 0 for category_spent in spent]

    percentage_bars = [f"{level:>3}| {''.join('o  ' if percentage >= level else '   ' for percentage in percentages)}" for level in range(100, -1, -10)]

    horizontal_line = f"    {'-' * (3 * len(names) + 1)}"
    
    hight = max(len(name) for name in names)
    names_equated_by_length = [name.ljust(hight) for name in names]
    vertical_names = ["     " + ''.join(f"{letter}  " for letter in letters) for letters in zip(*names_equated_by_length)]

    return "\n".join(["Percentage spent by category", *percentage_bars, horizontal_line, *vertical_names])
