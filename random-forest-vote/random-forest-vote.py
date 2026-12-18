def random_forest_vote(predictions: list) -> list:
    """
    Returns the majority-vote label for every sample.
    """
    # Write code here
    maj = []
    
    for i in range(len(predictions[0])):
        votes = {}
        for t in range(len(predictions)):
            votes[predictions[t][i]] = votes.get(predictions[t][i],0) + 1

        max_votes = max(votes.values())
        min_class_label = min(class_label for class_label, val in votes.items() if val==max_votes)
        maj.append(min_class_label)


    return maj
        