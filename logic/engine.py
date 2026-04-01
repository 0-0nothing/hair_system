def calculate_result(scores):
    total = sum(scores)

    if total < 20:
        return "scalp_issue"
    elif total < 40:
        return "damage"
    elif total < 60:
        return "growth"
    else:
        return "hair_loss"