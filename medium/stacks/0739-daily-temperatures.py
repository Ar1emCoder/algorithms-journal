class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        answer = [0] * n
        stack = []

        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev_day = stack.pop()
                answer[prev_day] = i - prev_day

            stack.append(i)

        return answer


# Time Complexity: O(N) - так как один проход по исходному массиву
# Space Complexity: O(N) - создаём два массива answer для итоговых данных и stack для обработки и вычислений
