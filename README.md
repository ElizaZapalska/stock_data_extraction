# Stock data extraction

Python solution that navigates to the London Stock Exchange (https://www.londonstockexchange.com/) website and downloads \
the most recent values for a specified list of stocks.

The end user can provide the list of companies he needs to know the stock value.
It's needed to provide the stock code.

After calling the program with cvs input, the user gets CVS with the recent rates and timestamps.


Usage:
 python3 __main__.py --csv_input=resources/LondonStockExchangeInput.csv --csv_output=output.csv


Run tests:
python3 -m pytest -vvs .


