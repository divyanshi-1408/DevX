
def calculate_precision(retrieved_ids, relevant_ids):

    if not retrieved_ids:
        return 0

    correct = len(
        set(retrieved_ids) & set(relevant_ids)
    )

    return correct / len(retrieved_ids)


def calculate_recall(retrieved_ids, relevant_ids):

    if not relevant_ids:
        return 0

    correct = len(
        set(retrieved_ids) & set(relevant_ids)
    )

    return correct / len(relevant_ids)


def calculate_f1(precision, recall):

    if precision + recall == 0:
        return 0

    return 2 * precision * recall / (precision + recall)


# Precision at K
def calculate_precision_at_k(retrieved_ids, relevant_ids, k=3):

    top_k = retrieved_ids[:k]

    if not top_k:
        return 0

    correct = len(
        set(top_k) & set(relevant_ids)
    )

    return correct / len(top_k)


# Recall at K
def calculate_recall_at_k(retrieved_ids, relevant_ids, k=3):

    if not relevant_ids:
        return 0

    top_k = retrieved_ids[:k]

    correct = len(
        set(top_k) & set(relevant_ids)
    )

    return correct / len(relevant_ids)
