/*
 * OS Lab - Week 3(1) Program 1 : fork(), getpid(), getppid(), wait()
 * The parent creates a child process. Both print their PID and their
 * parent's PID. The parent waits for the child and prints its exit status.
 */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/wait.h>

int main(void)
{
    printf("Before fork: PID = %d, PPID = %d (shell)\n", getpid(), getppid());

    pid_t pid = fork();                     /* create a new process */

    if (pid < 0) {                          /* fork failed */
        perror("fork");
        exit(1);
    }
    else if (pid == 0) {                    /* ---- child process ---- */
        printf("[Child ] PID = %d, PPID = %d  (fork returned 0)\n",
               getpid(), getppid());
        for (int i = 1; i <= 3; i++) {
            printf("[Child ] working... step %d\n", i);
            sleep(1);
        }
        printf("[Child ] finished, exiting with status 7\n");
        exit(7);
    }
    else {                                  /* ---- parent process ---- */
        printf("[Parent] PID = %d, PPID = %d  (fork returned child PID %d)\n",
               getpid(), getppid(), pid);
        printf("[Parent] waiting for child %d to finish...\n", pid);

        int status;
        pid_t done = wait(&status);         /* block until child exits */

        if (WIFEXITED(status))
            printf("[Parent] child %d terminated, exit status = %d\n",
                   done, WEXITSTATUS(status));
        printf("[Parent] done.\n");
    }
    return 0;
}
