matrix_orig = [
    [1, 2, 3],
    [5, 6, 7],
    [9, 10, 11],
]

def print_matrix(matrix):
    for row in matrix:
        for element in row:
            print(element, end=' ')
        print()

print_matrix(matrix_orig)

# round left
def round_left(matrix):
    matrix_round = [[] for _ in range(len(matrix))]

    for i in range(len(matrix)):
        for j in range(1, 4):
            matrix_round[-j].append(matrix[i][j-1])

    return matrix_round

left1 = round_left(matrix_orig)
left2 = round_left(left1)
left3 = round_left(left2)

rounds = [
    left1,
    left2,
    left3
]
print('---------------------------')

for round in rounds:
    print_matrix(round)
    print('---------------------------')

'''
1 2 3 
5 6 7 
9 10 11 
'''

'''
3 7 11
2 6 10
1 5 9
'''