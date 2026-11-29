# METCS526
All the assignements and homeworks are uploaded here for the BU MET CS 526 class.


**Note: All the exercises require read_check.py for them to run**


**Problem 1:**


**HOW TO RUN:** Locate the directory with the code and test files then run: 
*python3 merge_sort.py small.txt*


*python3 merge_sort.py medium.txt*


*python3 merge_sort.py large.txt*


*python3 quick_sort.py small.txt*
    
    
*python3 quick_sort.py medium.txt*


*python3 quick_sort.py large.txt*
    
    
*python3 insertion_sort.py small.txt*


*python3 insertion_sort.py medium.txt*


*python3 insertion_sort.py large.txt*

**See output: Example1.1 through Example1.9**


Insertion sort:
The front of the list is the sorted part. At the start it is only the first value. For each position from the second one to the end, remember the value at that position *the key*. Then look at the position just before it. While that position is not past the front of the list (it is 0 or more) and the value there is larger than the key, move that value one spot to the right and move one position further left. When the loop stops, either the value there is less than or equal to the key, or the front of the list has been passed. Put the key in the spot just after that position. If the key is the smallest value so far, the loop runs all the way to the front and the key goes in the first spot. The sorted part is now one value longer. Move on to the next position.


Merge sort:
If the list has 0 or 1 values, it is already sorted, so return it. Otherwise find the middle position and split the list into a left half and a right half. Sort each half by calling merge sort on it. Then merge the two sorted halves into one result list. Keep one position in each half, both starting at 0. While neither half has run out, compare the two values at those positions. Add the smaller one to the result and move that half's position forward by 1. If they are equal, take the one from the left half, so equal values keep their original order. When one half runs out, the values left in the other half are all larger than everything in the result and already sorted, so add them to the end.

Quick sort: Pivot rule is the **last** element of the current section:
Take the last value of the section as the pivot. Keep a position *i* that marks where the next value smaller than the pivot should go; it starts at the front of the section. Go through every other value in the section. If a value is smaller than the pivot, swap it into position *i* and increase *i* by 1. Afterwards, every value before *i* is smaller than the the pivot, and every value from *i* up to the pivot is greater than or equal to it. Swap the pivot into position *i*. The pivot is now in its final sorted spot. Then sort the part to the left of the pivot and the part to the right of it the same way. A part with 0 or 1 values is already sorted, so the recursion stops there.


**Problem 2:**


**HOW TO RUN:** Locate the directory with the code and test files then run: 


*python3 radix_sort.py small.txt*


*python3 radix_sort.py medium.txt*


*python3 radix_sort.py large.txt*

**See output: Example2.1 through Example2.3**


For this exercise, base 10 is used.


LSD radix sort:
Find the largest value in the list. It has the most digits, so it tells us how many passes are needed. Start with *exp* = 1, which picks out the ones digit. While the largest value still has a digit at *exp* (largest//exp > 0), sort the list by that digit and multiply exp by 10 to move to the next digit, so tens, hundreds and so on. Each pass sorts by one digit with counting sort:
First count how many values have each digit 0-9. The digit of *x* is (x//exp)%10. Then, go through the counts from digit 1 to 9 and add the previous count to each one. Now *count[d]* is the position just after where the last value with digit d belongs. Then, go through the list from the END to the front. For each value, find its digit *d*, decrease *count[d]* by 1, and put the value in the output at position *count[d]*. After the pass for the highest digit, the list is sorted.

Each pass has to be stable since, after sorting by a digit, values with the same digit must keep the order the earlier (lower digit) passes gave them. That order is what sorts them by their lower digits. If a pass were not stable, it would scramble that order and the final list would not be sorted. Counting sort is made stable by placing values from the end of the list backwards.


**Problem 3:**


**HOW TO RUN:** Locate the directory with the code and test files then run: 


*python3 stable_matching.py marraige_ten.txt*


*python3 stable_matching.py marriage_hundred.txt*


*python3 stable_matching.py marraige_thousand.txt*


*python3 stable_matching.py badInput.txt*


**See output: Example3.1 through Example3.4**


Data structures:


For men's preferences is a dictionary: man to list of women, most preferred first.


For woman's rank it is a dictionary: woman to dict {man: position in her list}. Lower is better, so she compares two men in one step.


For next_choice it is a dictionary: man to index of the next woman on his list to propose to, so he never proposes to the same woman twice.


For husband it is a dictionary: woman to the man she is currently matched with.
  
  
For free_men it is a  list of unmatched men, used as a stack.

Algorithm goes as follows:
At the start every man is free and no woman is matched. While there is a free man, take a man off the free list. Look up the next woman on his list he has not proposed to yet (next_choice), and increase next_choice by 1 so he never proposes to her again. If she is not matched, she accepts and they are matched. If she is matched, she compares him with her current partner using rank. If he has the lower rank (she prefers him), she switches to him and her old partner goes back on the free list. Otherwise she rejects him and he goes back on the free list. Next time he he is taken, he proposes to the next woman on his list. The loop ends when every man is matched. Each man proposes to each woman at most once, so there are at most n^2 proposals.

The matching is stable because if we suppose man *M* prefers woman *W* to his final partner. Then *M* proposed to *W* before his final partner, because he proposes in order of preference. *W* either rejected him or later left him, and both only happen for a man she prefers. A woman only ever trades up, so she ends with someone she likes better than *M*. So *W* does not prefer *M*, and no unstable pair can exist.
