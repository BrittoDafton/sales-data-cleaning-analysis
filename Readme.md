# Sales Data Cleaning and Analysis

A beginner-friendly data project where I took a messy sales file and cleaned it with Python and pandas, then analysed it to find what drives profit.
Why I built this
Real data is rarely clean. I wanted to practise the work that analysts and ML engineers spend most of their time on: finding what is wrong with a dataset, fixing it carefully, and then asking useful questions of the cleaned data.
The data
The file has 208 sales orders across several regions and countries, with columns for Order ID, Order Date, Region, Country, Sales Channel, Product Description, Units Sold, Unit Price, Discount, Unit Cost, Revenue, COGS, Gross Profit and Total Profit.
The data is sample data, created for practice. It was built to contain the kinds of problems you find in real files.

# Problems I found
• Duplicate orders, some exact copies and some hidden by different spellings
• The same country written in different ways, like USA, U.S.A and united states
• Extra spaces and mixed capitals in the Sales Channel column
• Dates stored as text in different formats
• Discounts stored as text, like 15%
• Impossible values: negative units sold and one order of 999 units
• Blank values in Region, Units Sold, Unit Price and Discount

# How I cleaned it
1.  Inspected the data first with head, info, shape and a count of blanks, so I knew what I was dealing with.
2.  Cleaned the text columns. I trimmed spaces, fixed the capitals, and mapped different spellings of the same country to one standard value. I checked the result with unique values and found one spelling I had missed, which I then fixed.
3.  Converted the dates to real date values and counted how many failed. None did.
4.  Converted the discount from text to numbers and put everything on the same 0 to 1 scale.
5.  Flagged impossible values in Units Sold and turned them into blanks instead of guessing.
6.  Filled the blanks with a method that fits each column:
    ◦ Unit Price: the median price of the same product
    ◦ Discount: the overall median
    ◦ Units Sold: worked back from Revenue, price and discount
    ◦ Region: labelled Unknown
7.  Removed duplicates, first exact copies and then by Order ID after the text was clean.
8.  Checked the result. The final file has 200 rows and 14 columns, with no blanks and the right data types.
   
# What I found
    • Asia earns the most profit, followed by Europe and North America. Profit that could not be assigned to a region is about 190 thousand, because those regions were blank in the original file.
    • Smartphones earn the most profit overall. Tablets sell the most units, but each smartphone sale earns more.
    • November is the best month for profit, followed by June.
    • Higher discounts mean lower profit. Average profit per order falls steadily as the discount rises from 0 to 20 percent. This shows the two move together. It does not prove that discounts alone caused the drop.
    • Offline earns more in total, online earns more per order. Offline has more orders (113 against 87), which is why it wins on total profit. The average profit per order is higher online.
    Assumptions and limits
    • Where I filled blanks with a median, the numbers are estimates. A real project would ask the data owner for the missing values.
    • Total Profit and Gross Profit are the same in this data, because there are no other expenses.
    • The data is sample data, so the findings are for practice and should not be treated as real business results.
   
   # Tools
    Python, pandas, openpyxl, VS Code, Git and GitHub.
    How to run it
9.  Install the libraries: pip install pandas openpyxl
10. Put messy_sales_data.xlsx in the same folder.
11. Run python clean.py to create clean_sales_data.xlsx.
12. Run python analysis.py to see the findings.
    What I learned
    • Check the data before changing it, and check it again after every fix.
    • Do not delete rows with blanks. Filling them carefully keeps real orders in the data.
    • Correlation is not the same as cause. Be careful about what the numbers really say.
    • Writing down my assumptions matters as much as the code.
    What I would do next
    • Train a machine learning model to predict profit from product, units, discount and region.
    • Wrap the cleaning steps in reusable functions so I can apply them to any new dataset.
    
    # About me
    I’m Britto, a BCA graduate building skills in Python and machine learning. I’m looking for a junior Python developer or data role in Bangalore, Hyderabad or Pune.
