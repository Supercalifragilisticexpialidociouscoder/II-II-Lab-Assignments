#!/bin/bash
# OS Lab - Week 1(1): Basic Linux file system commands
# (create, copy, move and delete files and directories)

pwd                                   # print present working directory
ls                                    # list files
mkdir os_lab/week1_1                  # create a directory
cd os_lab/week1_1                     # change directory
pwd
mkdir docs backup                     # create two directories
mkdir -p project/src/main             # create nested directories
touch notes.txt marks.txt             # create empty files
ls                                    # list files
ls -l                                 # long listing (permissions, size, date)
ls -a                                 # include hidden entries
echo "Operating Systems Lab - Week 1" > notes.txt   # write text to a file
echo "Linux file system commands" >> notes.txt      # append text
cat notes.txt                         # display file contents
seq 1 25 > numbers.txt                # file with numbers 1..25
head -5 numbers.txt                   # first 5 lines
tail -3 numbers.txt                   # last 3 lines
head -n 3 notes.txt numbers.txt       # first lines of several files
more notes.txt                        # view file page by page

# ---------- copy ----------
cp notes.txt backup/                  # copy file into a directory
cp notes.txt notes_copy.txt           # copy file with new name
cp -r docs backup/                    # copy a directory recursively
ls -R backup                          # recursive listing

# ---------- move / rename ----------
mv marks.txt docs/                    # move file into a directory
mv notes_copy.txt notes_v2.txt        # rename a file
ls -l . docs

# ---------- delete ----------
rm notes_v2.txt                       # delete a file
rmdir docs                            # fails: directory not empty
rm docs/marks.txt
rmdir docs                            # delete empty directory
rm -r backup                          # delete directory with contents
rmdir -p project/src/main             # delete nested empty directories
ls -l
cd ..                                 # go to parent directory
pwd
cd ~                                  # go to home directory
pwd
man mkdir | head -18                  # manual page of a command
