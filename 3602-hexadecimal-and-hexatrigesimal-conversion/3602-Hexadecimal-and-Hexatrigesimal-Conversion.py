import string

class Solution:
    def concatHex36(self, n: int) -> str:
        n_squared = n * n
        n_cubed = n * n * n

        def toBase(num):
            if num == 0:
                return '0'
            
            alphabet = string.digits + string.ascii_uppercase
            sign = '-' if num < 0 else ''
            num = abs(num)
            digits = []

            while num > 0:
                num, remainder = divmod(num, 36)
                digits.append(alphabet[remainder])
            
            return sign + ''.join(reversed(digits))

        
        return f'{n_squared:X}{toBase(n_cubed)}'