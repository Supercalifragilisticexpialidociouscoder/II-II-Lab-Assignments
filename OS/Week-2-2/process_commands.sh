#!/bin/bash
# OS Lab - Week 2(2): Monitoring and controlling processes
ps                                   # processes of current terminal
sleep 300 &                          # start background job [1]
sleep 400 &                          # start background job [2]
jobs                                 # list jobs of this shell
ps -o pid,ppid,stat,etime,cmd        # custom columns (PID, parent, state)
pgrep -a -u abhiram sleep            # find processes by name
sleep 500                            # foreground job, then press Ctrl+Z
jobs -l                              # job 3 is Stopped
bg %3                                # resume job 3 in background
fg %1                                # bring job 1 to foreground, Ctrl+C ends it
kill %2                              # send SIGTERM to job 2
kill -9 $(pgrep -n -u abhiram sleep) # SIGKILL newest sleep process
top -b -n 1 -u abhiram | head -14    # snapshot of top for this user
nice -n 10 sleep 60 &                # start with lower priority
renice -n 15 -p $!                   # change priority of running process
kill -STOP %1 ; kill -CONT %1        # pause / resume a process
kill -l                              # list all signals
