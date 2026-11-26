
import ast
import pickle
import pandas as pd
import os
import re

# Load trained machine learning model
MODEL_PATH = os.path.join("model", "pyfix_model.pkl")
DATASET_PATH = os.path.join("data", "error_dataset.csv")

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

# Load error explanations and solutions
df = pd.read_csv(DATASET_PATH)


def get_error_details(error_type):
    """Get explanation and suggested fix from the dataset."""

    result = df[df["error_type"] == error_type]

    if not result.empty:
        return {
            "error_type": error_type,
            "explanation": result.iloc[0]["explanation"],
            "suggested_fix": result.iloc[0]["suggested_fix"]
        }

    return {
        "error_type": error_type,
        "explanation": "An error was detected.",
        "suggested_fix": "Review your Python code and check the error message."
    }


def analyze_input(user_input):
    """Analyze Python code or a pasted error message."""

    user_input = user_input.strip()

    if not user_input:
        return {
            "status": "empty",
            "message": "Please enter Python code or an error message."
        }

    # Check whether the input is a traceback or error message
    is_traceback = "Traceback (most recent call last)" in user_input
    is_error_message = bool(
        re.search(r"\b\w*Error\s*:", user_input)
    )

    if is_traceback or is_error_message:
        # Extract the final exception line from a traceback
        error_line = user_input.splitlines()[-1].strip()

        prediction = model.predict([error_line])[0]
        details = get_error_details(prediction)

        return {
            "status": "error_detected",
            "error_type": details["error_type"],
            "explanation": details["explanation"],
            "suggested_fix": details["suggested_fix"]
        }

    # Check Python code syntax without executing it
    try:
        ast.parse(user_input)

        return {
            "status": "success",
            "message": "No syntax errors detected!",
            "details": "Your code passed the basic Python syntax check. Runtime errors may still occur."
        }

    except IndentationError as error:
        details = get_error_details("IndentationError")

        return {
            "status": "error_detected",
            "error_type": "IndentationError",
            "line": error.lineno,
            "explanation": details["explanation"],
            "suggested_fix": details["suggested_fix"]
        }

    except SyntaxError as error:
        details = get_error_details("SyntaxError")

        return {
            "status": "error_detected",
            "error_type": "SyntaxError",
            "line": error.lineno,
            "explanation": details["explanation"],
            "suggested_fix": details["suggested_fix"]
        }
