"""
621. Task Scheduler

You are given an array of CPU tasks, each labeled with a letter from A to Z, and a number n. Each CPU interval can be idle or allow the completion of one task. Tasks can be completed in any order, but there's a constraint: there has to be a gap of at least n intervals between two tasks with the same label.
Return the minimum number of CPU intervals required to complete all tasks.
 
Example 1:
Input: tasks = ["A","A","A","B","B","B"], n = 2
Output: 8
Explanation: A possible sequence is: A -> B -> idle -> A -> B -> idle -> A -> B.
After completing task A, you must wait two intervals before doing A again. The same applies to task B. In the 3rd interval, neither A nor B can be done, so you idle. By the 4th interval, you can do A again as 2 intervals have passed.

Example 2:
Input: tasks = ["A","C","A","B","D","B"], n = 1
Output: 6
Explanation: A possible sequence is: A -> B -> C -> D -> A -> B.
With a cooling interval of 1, you can repeat a task after just one other task.

Example 3:
Input: tasks = ["A","A","A", "B","B","B"], n = 3
Output: 10
Explanation: A possible sequence is: A -> B -> idle -> idle -> A -> B -> idle -> idle -> A -> B.
There are only two types of tasks, A and B, which need to be separated by 3 intervals. This leads to idling twice between repetitions of these tasks.

Constraints:
1 <= tasks.length <= 104
tasks[i] is an uppercase English letter.
0 <= n <= 100
"""

import heapq
from typing import List

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # 우선 각 task의 등장 빈도를 계산
        freq = {}
        for task in tasks:
            if task in freq:
                freq[task] += 1
            else:
                freq[task] = 1
        
        # 파이썬에서 제공하는 heapq(= min heap임) 이용 
        maxheap = [-v for v in freq.values()]
        heapq.heapify(maxheap)

        total_intervals = 0           # 전체 작업 수행 횟수

        while maxheap:
            temp = []
            cycle = n + 1    # 한 사이클 크기 -> 동일한 라벨을 가진 task 사이의 간격이 n이므로
            count = 0        # 실제 task 수행횟수

            # 한 사이클동안 등장 횟수가 가장 많은 task 순서대로 한 번씩 수행 = 값을 하나씩 줄임
            while cycle > 0 and maxheap:
                current = heapq.heappop(maxheap)
                current += 1                # maxheap에는 등장 횟수의 부호가 반전되어 저장됨 -> 1을 더해야 값이 작아짐
                if current < 0: 
                    temp.append(current)

                cycle -= 1
                count += 1

            # 한 사이클 종료
            if temp:
                # 한 사이클이 끝났지만 아직 task가 남은 경우
                # count는 실제로 task를 수행한 시간, cycle은 한 사이클이 끝난 뒤 남아있는 잉여(idle) 시간
                # 둘을 더해줌으로써 동일한 라벨을 가진 task간의 간격(n)을 유지
                total_intervals += count + cycle
            else:
                # 마지막 사이클의 경우 잉여 시간을 추가할 필요 없이 곧바로 끝냄
                total_intervals += count
            
            # heap에 남은 task를 다시 집어넣음
            for task in temp:
                heapq.heappush(maxheap, task)

        return total_intervals
    
sol = Solution()
task = ["A","A","A","B","B","B"]
sol.leastInterval(task, 2)

