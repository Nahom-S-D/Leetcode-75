count = {}
        for row in grid:
            row = tuple(row)
            count[row] = count.get(row, 0) + 1
        answer = 0
        for col in zip(*grid):
            col = tuple(col)
            if col in count:
                answer += count[col]
        return answer
