# Example python state machine

Hi! I created this to showcase what a state machine is and how it's implemented in Python

## A little bit of theory

So, the state machine is an **object** that has some **states** and **transitions** between these states.
The easiest example is a traffic light. It has 3 **states**:

* RED
* YELLOW
* GREEN

And it only has these **transitions**:

* RED -> YELLOW
* YELLOW -> GREEN
* GREEN -> YELLOW
* YELLOW -> RED

So you can't just switch from green to red instantly. That's how a state machine prevents logic errors.

## How to run the code

You'll first need to make a virtual environment and install dependencies:

``` bash
# FOR LINUX / MAC OS
python3 -m venv .venv
source ./.venv/bin/activate
pip install -r requirements.txt

# FOR WINDOWS
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### Showcase

In the same terminal where virtual environment is activated, run:

``` bash
python main.py
```

### Manual

If you want to experiment with the machine on your own, do the following:

``` bash
> python
Python 3.14.2 ...
Type "help", "copyright", "credits" or "license" for more information.
>>> from main import light
>>> # Now you can do whatever you want with it!
```
