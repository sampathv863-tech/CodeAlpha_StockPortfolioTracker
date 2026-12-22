# 📈 Stock Portfolio Tracker – Python

A simple console-based Stock Portfolio Tracker developed using Python. This application allows users to select stocks, enter their quantities, calculate individual and total investment values, and save their portfolio details into a text file.

## 📌 Project Overview

The Stock Portfolio Tracker is a beginner-friendly Python project designed to manage a simple stock portfolio using predefined stock prices.

Users can enter stock symbols and the number of shares they own. The program calculates the investment value of each stock and keeps track of the total investment.

It also handles invalid inputs, prevents negative or zero quantities, supports repeated purchases of the same stock, and saves the final portfolio summary into a `.txt` file.

## ✨ Features

- Predefined stock prices stored using a Python dictionary.
- User input for stock symbols and quantities.
- Automatic conversion of stock symbols to uppercase.
- Validation of stock symbols.
- Calculation of individual stock investment values.
- Calculation of total portfolio investment.
- Support for multiple stock entries.
- Duplicate stock handling by combining quantities.
- Input validation for positive integer quantities.
- Exception handling using `try-except`.
- Option to finish entering stocks using the `DONE` command.
- Automatic saving of portfolio details into a text file.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **IDE:** Visual Studio Code
- **Module:** No external libraries required.

## 📚 Python Concepts Used

This project helped me practise the following Python concepts:

- Variables and Data Types
- Dictionaries and Dictionary Operations
- Strings and String Methods
- User Input and Output
- Type Conversion (`int()`)
- Conditional Statements (`if-else`)
- While Loop
- For Loop
- Logical and Membership Operators
- Arithmetic Operations
- Accumulator Variables
- Exception Handling (`try-except`)
- `continue` and `break` Statements
- File Handling (`open()`, `write()`, `with open()`)
- String Formatting using f-strings

## 🚀 How to Run the Project

### Prerequisites

- Python 3 installed on your system.
- Visual Studio Code or any Python-supported code editor.

### Installation Steps

**1. Clone the repository**

```bash
git clone https://github.com/sampathv863-tech/CodeAlpha_StockPortfolioTracker.git
```

**2. Navigate to the project directory**

```bash
cd CodeAlpha_StockPortfolioTracker
```

**3. Run the Python program**

```bash
python stock_tracker.py
```

No additional Python packages are required.

## 🎯 How to Use

1. Run the Python program.
2. Enter a valid stock symbol from the predefined stock list.
3. Enter the number of shares.
4. The program calculates the investment value.
5. Add more stocks as required.
6. If you enter the same stock again, the quantities are combined.
7. Enter `DONE` when you finish adding stocks.
8. The program displays the portfolio summary and total investment.
9. The portfolio details are saved automatically in `portfolio.txt`.

## 💻 Sample Output

```text
------- Welcome to the Stock Portfolio Tracker -------

Enter the stock name or 'DONE' to finish: AAPL
Enter the quantity: 4

Stock added to your portfolio.

Enter the stock name or 'DONE' to finish: TSLA
Enter the quantity: 5

Stock added to your portfolio.

Enter the stock name or 'DONE' to finish: DONE

------- Your Total Investment -------

AAPL : 4 shares at $180 per share
Individual investment: $720

TSLA : 5 shares at $250 per share
Individual investment: $1250

Total investment is $1970
```

*Note: The stock prices are manually predefined example values and are not real-time market prices.*

## 📄 Output File

The application automatically generates a `portfolio.txt` file containing the portfolio details.

The file includes:

- Stock symbols
- Number of shares
- Price per share
- Individual investment values
- Total portfolio investment

This allows users to view their portfolio information even after the program has finished running.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Working with Python dictionaries to manage stock information.
- Implementing investment calculations using arithmetic operations.
- Handling multiple user inputs using loops.
- Validating user input and handling exceptions.
- Managing repeated stock entries.
- Working with text files to store application data.
- Improving logical thinking and debugging skills.

## 👨‍💻 Author

**Sampath Varma**

GitHub: [sampathv863-tech](https://github.com/sampathv863-tech)

---

⭐ If you like this project, feel free to star the repository!
