# cryptic_number
Python program to find Cryptic Numbers in a given range based on divisibility, palindrome, and unique digit constraints.
# 🔐 Cryptic Number Finder 

## 📌 Problem Statement

You are given two integers **L** and **R** representing a range (inclusive).
A number is called a **Cryptic Number** if it satisfies ALL of the following conditions:
1. It is divisible by 7.
2. It is NOT divisible by 5.
3. It is NOT a palindrome.
4. It does NOT contain any repetitive digits.
Print all Cryptic Numbers in increasing order separated by a single space.
If no such number exists, print `-1`.

---

## 🖥️ Input Format 

Single line containing two space-separated integers:

L R

## 📤 Output Format

Print valid numbers separated by a single space.
If none exist, print:
-1

## 🧠 Approach

For each number from **L to R**:

- Check if divisible by 7
- Ensure not divisible by 5
- Reverse the number manually to check palindrome
- Extract digits one by one to check repetition
- Print if all conditions are satisfied

## ⏱️ Time Complexity

O(N × D)
Where:
- N = Number of values in range
- D = Number of digits per number

## ✅ Sample Test Cases
### Test Case 1
Input:
10 50

Output:
14 21 28 42 49

### Test Case 2
Input:
70 80

Output:
-1

### Test Case 3
Input:
100 150

Output:
126 147
