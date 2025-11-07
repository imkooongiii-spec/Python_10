# Python 10주차 과제

---

## 1. 프로젝트 폴더 구조

```
C:.
    ex01.py
    ex02.py
    ex03.py
    ex04.py
    ex05.py
    ex06.py
    ex07.py
    README.md
```

---

## 2. 수행 과정

1. **첫 번째 커밋**

   - commit 메시지: 첫 번째 커밋 과제 #25
   - 기능: a = a = input().split()
     b = list(map(int, input().split()))
     date = dict(zip(a,b))

del date['alpha']
del date['delta']
print(date)

2. **두 번째 commit**

   - commit 메시지: 두 번째 커밋 과제 #26
   - 수정/추가한 내용: park = dict({'korean' : 94, 'english': 91, 'mathematics': 89, 'science': 83})

print(park['english'])
print(park['science'])

3. **세 번째 commit**
   - commit 메시지: 세 번째 커밋 과제 #27
   - 수정/추가한 내용: kim = dict({'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83})
     kim.update(korean = 100, english = 100, mathematics = 100, science = 100)

print(kim)

4. **네 번째 commit**
   - commit 메시지: 네 번째 커밋 과제 #28
   - 수정/추가한 내용: lee = dict({'korean': 94, 'english': 91, 'mathematics': 89, 'science' : 83})

print('english' in lee)
del lee['english']

print(lee)

5. **다섯 번째 commit**

- commit 메시지: 다섯 번째 커밋 과제 #29
- 수정/추가한 내용: lim = dict({'korean': 94, 'english': 91, 'mathematics': 89, 'science' : 83})

print(lim.items())

6. **여섯 번째 commit**

- commit 메시지: 여섯 번째 커밋 과제 #30
- 수정/추가한 내용: choi = dict({'korean': 94, 'english': 91, 'mathematics': 89, 'science' : 83})
  x = {key for key, value in choi.items() if value >= 90}

print(x)

7. **일곱 번째 commit**

- commit 메시지: 일곱 번째 커밋 과제 #31
- 수정/추가한 내용: yoo = dict({'korean': 94, 'english' : 91, 'mathematics' : 89, 'science': 83})
  a = sum(yoo.values())
  b = len(yoo)

average = a / b
print(average)

8. **여덟 번째 commit**

- commit 메시지: 여덟 번째 커밋 README.md 추가
- 수정/추가한 내용: 프로젝트 폴더 구조, 수행과정
