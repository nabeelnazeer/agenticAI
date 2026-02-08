import google.cloud.aiplatform as aiplatform
import numpy as np
import datetime

class WealthManagementAgent:
    def __init__(self):
        aiplatform.init()

    def analyze_portfolio(self, portfolio_data):
        # Calculate allocation and diversification
        total_value = sum(asset['value'] for asset in portfolio_data)
        allocation = {asset['name']: asset['value']/total_value for asset in portfolio_data}
        diversification = len(allocation)
        return {
            'allocation': allocation,
            'diversification': diversification,
            'total_value': total_value
        }

    def assess_risk(self, portfolio_data):
        # Calculate volatility and Sharpe ratio (mocked)
        returns = np.array([asset.get('returns', 0.05) for asset in portfolio_data])
        volatility = np.std(returns)
        sharpe_ratio = np.mean(returns) / (volatility if volatility else 1)
        return {
            'volatility': volatility,
            'sharpe_ratio': sharpe_ratio
        }

    def recommend_investments(self, user_profile, portfolio_data):
        # Recommend based on risk tolerance (mocked)
        risk_tolerance = user_profile.get('risk_tolerance', 'medium')
        recommendations = []
        if risk_tolerance == 'high':
            recommendations.append('Increase allocation to equities')
        elif risk_tolerance == 'low':
            recommendations.append('Increase allocation to bonds and cash')
        else:
            recommendations.append('Maintain balanced allocation')
        # Placeholder for Google AI SDK advanced recommendation
        # ai_recommendation = self.google_ai_recommendation(user_profile, portfolio_data)
        return recommendations

    # Placeholder for Google AI SDK integration
    def google_ai_recommendation(self, user_profile, portfolio_data):
        # Use Vertex AI for advanced recommendations
        # Example: aiplatform.Model(...)
        return "AI-powered investment recommendation"

class PersonalFinanceAgent:
    def __init__(self):
        self.salary = 0
        self.expenses = []
        self.bills = []
        self.calendar = {}

    def add_salary(self, amount):
        self.salary = amount
        return f"Salary set to ${amount}"

    def add_expense(self, name, amount, date=None):
        expense = {'name': name, 'amount': amount, 'date': date or datetime.date.today()}
        self.expenses.append(expense)
        return f"Added expense: {name} (${amount}) on {expense['date']}"

    def add_bill(self, name, amount, due_date):
        bill = {'name': name, 'amount': amount, 'due_date': due_date}
        self.bills.append(bill)
        self.calendar[due_date] = f"Bill due: {name} (${amount})"
        return f"Added bill: {name} (${amount}) due on {due_date}"

    def show_calendar(self):
        return self.calendar

    def monthly_summary(self):
        total_expenses = sum(e['amount'] for e in self.expenses)
        total_bills = sum(b['amount'] for b in self.bills)
        net_income = self.salary - total_expenses - total_bills
        return {
            'salary': self.salary,
            'total_expenses': total_expenses,
            'total_bills': total_bills,
            'net_income': net_income
        }

    def financial_advice(self):
        summary = self.monthly_summary()
        advice = []
        if summary['net_income'] < 0:
            advice.append("Your expenses exceed your income. Consider reducing discretionary spending.")
        elif summary['net_income'] < summary['salary'] * 0.2:
            advice.append("You are saving less than 20% of your income. Try to increase your savings rate.")
        else:
            advice.append("Good job! You are managing your finances well.")
        if summary['total_bills'] > summary['salary'] * 0.5:
            advice.append("Bills are more than 50% of your income. Review recurring bills for possible reductions.")
        return advice

if __name__ == "__main__":
    agent = WealthManagementAgent()
    portfolio = [
        {'name': 'StockA', 'value': 50000, 'returns': 0.08},
        {'name': 'BondB', 'value': 30000, 'returns': 0.03},
        {'name': 'Cash', 'value': 20000, 'returns': 0.01}
    ]
    profile = {'risk_tolerance': 'medium'}
    print('Portfolio Analysis:', agent.analyze_portfolio(portfolio))
    print('Risk Assessment:', agent.assess_risk(portfolio))
    print('Investment Recommendations:', agent.recommend_investments(profile, portfolio))

    pf_agent = PersonalFinanceAgent()
    print("\nWelcome to Personal Finance Chat!")
    print("Available commands:")
    print("  add_salary - Set your monthly salary")
    print("  add_monthly_expense - Add a recurring monthly expense")
    print("  add_rent_bill - Add a rent bill with due date")
    print("  add_expense - Add an individual random expense")
    print("  show_calendar - Show upcoming bills and events")
    print("  summary - Show monthly financial summary")
    print("  advice - Get financial advice based on your data")
    print("  quit - Exit the chat\n")
    while True:
        cmd = input("Enter command: ")
        if cmd == "add_salary":
            amt = float(input("Enter salary amount: "))
            print(pf_agent.add_salary(amt))
        elif cmd == "add_monthly_expense":
            name = input("Monthly expense name: ")
            amt = float(input("Amount: "))
            print(pf_agent.add_expense(name, amt))
        elif cmd == "add_rent_bill":
            amt = float(input("Rent amount: "))
            due = input("Rent due date (YYYY-MM-DD): ")
            print(pf_agent.add_bill("Rent", amt, due))
        elif cmd == "add_expense":
            name = input("Expense name: ")
            amt = float(input("Amount: "))
            print(pf_agent.add_expense(name, amt))
        elif cmd == "show_calendar":
            print(pf_agent.show_calendar())
        elif cmd == "summary":
            print(pf_agent.monthly_summary())
        elif cmd == "advice":
            advice = pf_agent.financial_advice()
            for line in advice:
                print(line)
        elif cmd == "quit":
            break
        else:
            print("Unknown command. Please use one of the listed commands.")
