/*
 * OS Lab - Week 3(1) Program 3 : parent-child relationship / orphan process
 * The parent exits before the child. The child's getppid() changes because
 * the orphan is adopted by init / systemd (or a subreaper).
 */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(void)
{
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }

    if (pid == 0) {
        printf("[Child ] PID %d, parent is %d\n", getpid(), getppid());
        sleep(2);                                  /* parent exits meanwhile */
        printf("[Child ] parent has exited, new parent is %d (orphan adopted)\n",
               getppid());
        exit(0);
    }
    printf("[Parent] PID %d created child %d and exits without wait()\n",
           getpid(), pid);
    return 0;
}
