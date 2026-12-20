# Week 3(1) - Process System Calls

**Aim:** Write programs that use the process system calls fork(), exec(), wait(), getpid() and getppid(), and explain the parent-child relationship from the output.

## Files

- [`fork_wait.c`](fork_wait.c)
- [`fork_exec.c`](fork_exec.c)
- [`orphan.c`](orphan.c)

## Output

**Compiling and running fork_wait.c**

![Compiling and running fork_wait.c](output/output_1.png)

**Running fork_exec.c and orphan.c**

![Running fork_exec.c and orphan.c](output/output_2.png)

## Observation

- fork() is called once but returns twice: it returns the child's PID (e.g. 2263) in the parent and 0 in the child.
- The child's PPID equals the parent's PID (2262), and the parent's PPID is the shell (2244). This shows the parent-child hierarchy: shell -> parent -> child.
- wait() blocks the parent until the child terminates; WEXITSTATUS() gives the child's exit code (7).
- exec() replaces the child's program image with a new program (ls, date). The PID stays the same. If exec fails (no_such_program) it returns, so the child prints the error and exits with status 127.
- In orphan.c the parent exits without wait(); the running child is adopted by init (PID 1), so its getppid() changes from 2271 to 1.
