
class Solution:
    def numberToWords(self, num):

        if num == 0:
            return "Zero"

        ones = ["", "One", "Two", "Three", "Four", "Five",
                "Six", "Seven", "Eight", "Nine", "Ten",
                "Eleven", "Twelve", "Thirteen", "Fourteen",
                "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]

        tens = ["", "", "Twenty", "Thirty", "Forty",
                "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]

        def convert(n):
            if n == 0:
                return ""

            if n < 20:
                return ones[n]

            if n < 100:
                return tens[n // 10] + (
                    " " + convert(n % 10) if n % 10 else ""
                )

            return ones[n // 100] + " Hundred" + (
                " " + convert(n % 100) if n % 100 else ""
            )

        result = []

        billion = num // 1000000000
        million = (num // 1000000) % 1000
        thousand = (num // 1000) % 1000
        remainder = num % 1000

        if billion:
            result.append(convert(billion) + " Billion")

        if million:
            result.append(convert(million) + " Million")

        if thousand:
            result.append(convert(thousand) + " Thousand")

        if remainder:
            result.append(convert(remainder))

        return " ".join(result)
