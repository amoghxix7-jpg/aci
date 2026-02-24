P = [[0.8, 0.6, 0.6, 0.9],
     [0.1, 0.2, 0.9, 0.8],
     [0.3, 0.9, 0.4, 0.8],
     [0.9, 0.8, 0.1, 0.2]]

Q = [[0.1, 0.2, 0.7, 0.9],
     [1.0, 1.0, 0.4, 0.6],
     [0.0, 0.5, 0.0, 0.9],
     [0.9, 1.0, 0.8, 0.2]]

def max_min_composition(P, Q):
    rows_p = len(P)
    cols_p = len(P[0])
    rows_q = len(Q)
    cols_q = len(Q[0])
    result = [[0 for _ in range(cols_q)] for _ in range(rows_p)]

    for i in range(rows_p):
        for j in range(cols_q):
            min_values = []
            for k in range(cols_p): 
                min_values.append(min(P[i][k], Q[k][j]))
            result[i][j] = max(min_values)  

    return result

def max_dot_composition(P, Q):
    rows_p = len(P)
    cols_p = len(P[0])
    rows_q = len(Q)
    cols_q = len(Q[0])
    result = [[0 for _ in range(cols_q)] for _ in range(rows_p)]

    for i in range(rows_p):
        for j in range(cols_q):
            dot_product = []
            for k in range(cols_p):
                dot_product.append(P[i][k] * Q[k][j])
            result[i][j] = max(dot_product)

    return result

max_min_result = max_min_composition(P, Q)
max_dot_result = max_dot_composition(P, Q)

print("Max-Min Composition Result:")
for row in max_min_result:
    print(row)

print("\nMax-Dot Composition Result:")
for row in max_dot_result:
    print(row)