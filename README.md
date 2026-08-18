# Currency Converter API

A Python-based currency converter that retrieves current exchange-rate data from a REST API and converts amounts between different currencies.

## Features

* Converts between different currencies
* Retrieves exchange-rate data through a REST API
* Processes JSON responses
* Accepts user input for amount and currency codes
* Handles invalid inputs and API connection errors
* Displays the exchange-rate date

## Technologies Used

* Python
* REST API
* JSON
* Requests library

## API

This project uses the **Frankfurter API** to retrieve exchange-rate data.

## How to Run

1. Install Python.
2. Install the Requests library:

```bash
pip install requests
```

3. Run the program:

```bash
python currency_converter.py
```

4. Enter the amount, source currency, and target currency when prompted.

### Example

```text
Currency Converter
Enter amount: 100
From currency (e.g. USD): USD
To currency (e.g. INR): INR
```

## Concepts Demonstrated

* REST API integration
* HTTP requests
* JSON data processing
* Python functions
* Exception handling
* User input validation
