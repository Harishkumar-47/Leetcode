class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
        x = []
        for i in range(1, n + 1):
            if i % 3 == 0 and i % 5 == 0:
                x.append("FizzBuzz")
            elif i % 3 == 0:
                x.append("Fizz")
            elif i % 5 == 0:
                x.append("Buzz")
            else:
                b = ""
                z = i
                while z != 0:
                    a = chr(z % 10 + ord("0"))
                    b = a + b
                    z = z // 10
                x.append(b)
        return x