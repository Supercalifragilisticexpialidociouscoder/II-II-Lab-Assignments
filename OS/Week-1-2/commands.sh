#!/bin/bash
# OS Lab - Week 1(2): Miscellaneous commands, I/O redirection and pipes

# ---------- Part 1 : miscellaneous commands ----------
date                                  # current date and time
date "+%d-%m-%Y %H:%M:%S"             # formatted date
cal                                   # calendar of current month
cal 2 2027                            # calendar of a given month/year
who                                   # users currently logged in
whoami                                # current user name
id                                    # user id and group id
echo "Welcome to OS Lab, $USER"       # print a message
clear                                 # clear the terminal screen
printf "101,Rahul,CSE,85\n102,Sneha,ECE,92\n103,Arjun,CSE,78\n104,Priya,IT,88\n105,Kiran,CSE,95\n" > students.txt
cat students.txt
wc students.txt                       # lines, words, characters
wc -l students.txt                    # count lines only
sort -t, -k2 students.txt             # sort by name (2nd field)
sort -t, -k4 -n -r students.txt       # sort by marks, highest first
grep CSE students.txt                 # search for a pattern
grep -c CSE students.txt              # count matching lines
find . -name "*.txt"                  # find files by name
history | tail -5                     # previously executed commands

# ---------- Part 2 : redirection ( > , >> , < , 2> ) ----------
date > info.txt                       # > creates / overwrites a file
cal >> info.txt                       # >> appends to a file
whoami >> info.txt
cat info.txt
echo "Total students:" > report.txt
wc -l < students.txt >> report.txt    # < takes input from a file
cat report.txt
ls nofile 2> error.txt                # 2> redirects error messages
cat error.txt

# ---------- Part 3 : pipes ( | ) ----------
grep CSE students.txt | sort -t, -k4 -n -r       # CSE students by marks
grep CSE students.txt | wc -l                     # number of CSE students
sort -t, -k4 -n -r students.txt | head -3 > top3.txt   # top 3 -> file
cat top3.txt
ls -l | grep ".txt" | wc -l                       # count .txt files
cut -d, -f3 students.txt | sort | uniq -c         # students per branch
