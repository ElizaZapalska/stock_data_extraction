# Stock data extraction

Python solution that navigates to the London Stock Exchange (https://www.londonstockexchange.com/) website and downloads \
the most recent values for a specified list of 10 stocks.

The end user can provide the list of companies he needs to know the stock value.
It's needed to provide the stock code.

After calling the program with cvs input, the user gets CVS with the recent rates and timestamps.



Run tests:
python3 -m pytest -vvs .