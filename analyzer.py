# analyzer.py

def calculate_average(scores):
    """
    Takes a list of numerical scores and returns the mathematical average.
    Returns 0 if the list is empty to prevent ZeroDivisionError.
    """
    if not scores:
        return 0
    return sum(scores) / len(scores)


def get_status(score, passing_mark=50):
    """
    Evaluates a single score against a passing threshold.
    Returns 'Pass' or 'Fail'.
    """
    return "Pass" if score >= passing_mark else "Fail"