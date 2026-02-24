def greedy_study_schedule(hours_needed, score_increase, available_hours):
    """Solves the study scheduling problem using the greedy algorithm.

    Args:
        hours_needed: A list of hours required to fully master each subject.
        score_increase: A list of score increases obtained by mastering each subject.
        available_hours: The total hours available for study.

    Returns:
        The maximum total score that can be achieved within the available time."""

    subjects = [(s/h, h, s) for h, s in zip(hours_needed, score_increase)]
    subjects.sort(reverse=True)  # Sort by score increase per hour in descending order

    total_score = 0
    for efficiency, hours, score in subjects:
        if hours <= available_hours:
            total_score += score
            available_hours -= hours
        else:
            fraction = available_hours / hours
            total_score += fraction * score
            break

    return total_score

# Example usage:
hours_needed = [3, 5, 2]  
score_increase = [30, 50, 20] 
available_hours = 6 

print("Maximum score:", greedy_study_schedule(hours_needed, score_increase, available_hours))
