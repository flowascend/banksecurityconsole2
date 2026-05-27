# Bank security console

This bank security console is for the Fufeltshmerts' Pakosti Incorporated bank, better known as FPI. If you've made it into this repository, you won't be able to run this code, since you don't have the rights to connect to DB, but feel free to use the code or its snippets.
This is a web panel that shows people in the vault, passcards and visits.

## How to install

> Python3 and pip3 should be already installed.
- Download the source code from the [Github Releases page](https://github.com/flowascend/banksecurityconsole/releases/latest)
- Unpack the source code
- Open the command line in the unpacked folder

Then use `pip` to install dependencies:
```
pip install -r requirements.txt
```

## How to run

Run the following command:
```
python manage.py runserver <your address, like localhost or 127.0.0.1>:<your port, like 8080 or 8000>
```