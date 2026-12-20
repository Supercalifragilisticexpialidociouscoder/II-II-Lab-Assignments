/*
 * OS Lab - Week 3(1) Program 2 : fork() + exec() + wait()
 * The child replaces itself with a new program using execvp().
 * The parent waits for every child and reports how it ended.
 * Usage: ./fork_exec            (runs "ls -l" and "date")
 */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/wait.h>

void run(char *argv[])
{
    pid_t pid = fork();
    if (pid < 0) {
        perror("fork");
        exit(1);
    }
    if (pid == 0) {                                   /* child */
        printf("[Child  %d] PPID %d -> exec(\"%s\")\n", getpid(), getppid(), argv[0]);
        fflush(stdout);
        execvp(argv[0], argv);                        /* only returns on error */
        perror("execvp failed");
        exit(127);
    }
    int status;                                       /* parent */
    waitpid(pid, &status, 0);
    if (WIFEXITED(status))
        printf("[Parent %d] child %d exited with status %d\n\n",
               getpid(), pid, WEXITSTATUS(status));
}

int main(void)
{
    printf("[Parent %d] started by shell %d\n\n", getpid(), getppid());

    char *cmd1[] = {"ls", "-l", NULL};
    char *cmd2[] = {"date", NULL};
    char *cmd3[] = {"no_such_program", NULL};        /* shows exec failure */

    run(cmd1);
    run(cmd2);
    run(cmd3);
    printf("[Parent %d] all children finished.\n", getpid());
    return 0;
}
