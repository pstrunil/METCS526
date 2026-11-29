import sys
from read_check import get_input_lines

def error(message): #error handling
    print("Error:", message)
    sys.exit(1)

lines = [line.split() for line in get_input_lines() if line.strip()] #gets lines

for words in lines: #gets words and prints
    print(" ".join(words))
print()

if not lines or len(lines[0]) != 1 or not lines[0][0].isdigit() or int(lines[0][0]) < 1: #error handling for first line
    error("first line must be a positive integer")
n = int(lines[0][0])
people = lines[1:]
if len(people) != 2*n: #error handing for number of people
    error(f"expected {2*n} person lines, got {len(people)}")

men_lines, women_lines = people[:n], people[n:] #name assignment for men and women
men = [p[0] for p in men_lines]
women = [p[0] for p in women_lines]
for group, label in ((men, "man"), (women, "woman")): #duplicate names checked within each gender, unisex names allowed across genders
    seen = set()
    for name in group:
        if name in seen:
            error(f"'{name}' appears more than once as a {label}")
        seen.add(name)

for p in men_lines: #error handling within preference lists
    if len(p) != n + 1 or set(p[1:]) != set(women):
        error(f"{p[0]}'s list must contain each of the {n} women exactly once")
for p in women_lines:
    if len(p) != n + 1 or set(p[1:]) != set(men):
        error(f"{p[0]}'s list must contain each of the {n} men exactly once")

men_prefs = {p[0]: p[1:] for p in men_lines} #men's preference lists
rank = {p[0]: {m: i for i, m in enumerate(p[1:])} for p in women_lines} #women's ranking of men
next_choice = {m: 0 for m in men} #next choice index for each man
husband = {}
free_men = list(men)

while free_men:
    m = free_men.pop() #get a man off the end of the list
    w = men_prefs[m][next_choice[m]] #get the next woman on his list
    next_choice[m] += 1 #increment the next choice index for that man
    if w not in husband: #if the woman is free, they become engaged
        husband[w] = m
    elif rank[w][m] < rank[w][husband[w]]: #comparing the ranking of the current man and the woman's current husband
        free_men.append(husband[w]) #if husband is less preferred, he becomes free
        husband[w] = m #updates the husband of the woman to the new man
    else:
        free_men.append(m) #if current husband is preferred, then the new man remains free and is added to the end of the list

for w in women:
    print(husband[w], w)