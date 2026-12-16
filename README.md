# life-choices-finance-simulator
python gui that compares budget scenarios and visualizes projected savings and debt 

# Life Choices: Finance Simulator

**CISC 121 | Queen's University**

## 🎬 Demo Video (30–120 seconds)

**Add your GitHub video link here before submitting.** The video should show the app running, demonstrate the scenario controls, and explain the chart and results.

## Project Description

Life Choices is a Python desktop application that helps users explore how monthly budget choices can affect savings and debt over time. Users enter a financial starting point, choose a monthly expense reduction for an alternative scenario, and compare both projections in a chart.

This is an educational simulator. It uses simplified assumptions and is not financial advice.

## Features

- Enter monthly take-home income, expenses, debt payments, and interest rate.
- Set starting savings, starting debt, and projection length.
- Compare a current budget with an alternative that reduces monthly expenses.
- View four chart lines for current and alternative savings and debt.
- See a results summary, including projected balances and an estimated debt-free month for the current plan.
- Load example values, reset the inputs, and receive a message when inputs need correction.

## Technologies Used

- Python 3
- Tkinter and ttk for the graphical interface
- Tkinter Canvas for the chart

The application uses only Python's standard library; no `pip` packages are required. Tkinter is included with most standard Python installations.

## Project Files

- `main.py` — creates the window, input controls, and scenario comparison.
- `finance_model.py` — calculates the monthly savings and debt projections.
- `chart_view.py` — draws the chart.

Keep all three Python files in the same folder.

## Installation and Running the Application

1. Install Python 3 from [python.org](https://www.python.org/downloads/) if it is not already installed. On Windows, select the option to add Python to PATH during setup.
2. Download or clone this repository and open its folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Start the program with one of these commands:

   ```text
   py main.py
   ```

   If `py` is unavailable, try:

   ```text
   python main.py
   ```

5. Click **Load example** to see a sample, or enter your own values and choose **Compare scenarios**.

## How the Projection Works

For each simulated month, the program adds monthly interest to the debt, subtracts the planned debt payment, and adds the remaining income after expenses and debt payment to savings. In the alternative scenario, the monthly expense amount is reduced by the value entered in **Monthly expense reduction** (down to a minimum of zero). The model holds the other inputs constant for the selected projection period.

The projection does not include taxes, fees, investment returns, income changes, or variable interest rates. Results are estimates based on the entered assumptions.

## Lessons Learned

While developing this project, I learned how to organize a Python application into separate classes and files. The finance model handles calculations, the chart class handles drawing, and the simulator class connects those parts to the user interface. I also learned how to collect values from Tkinter input fields, validate them, and display results visually.

## Wins

I am proud that the application lets users change several values and immediately compare two budget scenarios. I also connected the monthly calculations to a chart and added an example plan, reset control, and input validation to make the simulator easier to explore.

## Opportunities

If I continued developing the project, I would add savings goals with estimated target dates, allow users to save and reload scenarios, and support more detailed options such as changing income or interest rates over time. I could also improve the chart with clearer individual savings and debt scales.

## Acknowledgements

The application uses Python's built-in Tkinter library. No external images, assets, or third-party Python packages are used.
