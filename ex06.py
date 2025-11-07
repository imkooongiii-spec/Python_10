# 과제 30

choi = dict({'korean': 94, 'english': 91, 'mathematics': 89, 'science' : 83})
x = {key for key, value in choi.items() if value >= 90}

print(x)