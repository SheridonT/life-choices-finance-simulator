# Life Choices: Finance Simulator

**CISC 121 | Queen’s University**

**Demo Video**

https://screenapp.io/app/share/xlyzrQ-wddo5uWc_O9ZnXfJp <--- Demo Link

In the video, show the simulator running, try changing a few budget values, and explain how to read the results and chart.

## What the project does

Life Choices lets you explore how a monthly budget could affect savings and debt over time. Enter your current numbers, choose how much you’d like to reduce monthly expenses in an alternative plan, so you can compare both of the projections on a chart. 

The goal is to make potential changes to your financial situations visual. The results are estimates for your financial future. 

## Features

- Enter income, expenses, savings, debt, debt payments, and interest.
- Choose how many months to project.
- Compare your current plan with one that has lower monthly expenses.
- View savings and debt for both plans on a chart.
- See a summary of the projected balances and an estimated debt payoff month.
- Load an example, reset the inputs, and get a message if an entry needs correcting.

## Made with

- Python 3
- Tkinter and ttk for the app’s interface
- Tkinter Canvas for the chart

The project uses Python’s built-in libraries, no need to download extra libraries. 

## Project files

- `main.py` builds the window, handles user input, and runs the comparison.
- `finance_model.py` calculates the month-by-month projections.
- `chart_view.py` draws the chart.

Keep all three files in the same folder.

## Running the app

1. Install Python 3.
2. Open the project folder in VS Code or PyCharm.
3. Open a terminal in that folder.
4. Run: py main.py or python main.py

5. Choose "Load example" to see a sample, or enter own numbers and click "Compare scenarios".

## How the projection works

Each month, the simulator adds interest to the debt, subtracts the planned debt payment, and adds the remaining income after expenses and that payment to savings. For the alternative plan, it reduces monthly expenses by the amount you enter, all the way down to zero. The other inputs stay the same the entire projection.

## Lessons learned

I've made similar projects for assignments in high school, but adding a GUI was a new element to this. Learning how to use Tkinter canvas for the comparison chart was difficult at first, but got easier once I got used to that x and y go from top left to bottom right, instead of bottom right to top left. Il take this knowledge with me for future projects.

## Wins
I'm especially proud of the comparison part to the graph. Instead of making a boring financial predictor, I like how its possible to compare multiple different financial plans. 

## Opportunities to improve

If I keep working on the project, I’d like to add savings goals and estimate when a goal might be reached. I'd also like to add features where taxes can be calculated separate from expenses, or there being a net-monthly option. In a past project I did I implemented AI through a local Ollama model. I would like to improve this project to make it a more accurate and personal financial predictor/compare by also implementing that AI model in this program. 

## Acknowledgements

The app uses Python’s built-in Tkinter library. No third party packages were used. Google Gemini and ChatGPT were used to troubleshoot issues in the program. Gemini was used to serve as a guide for the gui portion. As I created this project in vs code, it predicted some of the code I was trying to write.
