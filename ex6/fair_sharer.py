def fair_sharer(values, num_iterations, share=0.1):
    """Runs num_iterations.
    In each iteration the highest value in "values" gives a fraction (share)
    to both the left and right neighbor. The leftmost field is considered
    the neighbor of the rightmost field.
    """
    # mit einer Kopie arbeiten, um das Original nicht zu verändern
    values = list(values)
    n = len(values)

    for _ in range(num_iterations):
        # Index des größten Wertes
        max_idx = values.index(max(values))

        # Nachbarn (zyklisch)
        left_idx = (max_idx - 1) % n
        right_idx = (max_idx + 1) % n

        # Betrag, der an jeden Nachbarn geht
        give = values[max_idx] * share

        # neue Werte berechnen (gleichzeitig)
        new_values = values.copy()
        new_values[max_idx] -= 2 * give
        new_values[left_idx] += give
        new_values[right_idx] += give

        values = new_values

    return values
