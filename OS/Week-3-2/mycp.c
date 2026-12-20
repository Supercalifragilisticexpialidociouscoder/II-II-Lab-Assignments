/*
 * OS Lab - Week 3(2) : Copy a file using the low-level I/O system calls
 *                       open(), read(), write() and close()
 * Usage   : ./mycp <source> <destination>
 * Every system call's return value is checked and errors are reported
 * with perror() / strerror(errno).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>
#include <fcntl.h>       /* open() and O_* flags  */
#include <unistd.h>      /* read(), write(), close() */
#include <sys/stat.h>

#define BUF_SIZE 4096

int main(int argc, char *argv[])
{
    if (argc != 3) {
        fprintf(stderr, "Usage: %s <source> <destination>\n", argv[0]);
        return 1;
    }

    /* 1. open source file for reading */
    int src = open(argv[1], O_RDONLY);
    if (src == -1) {
        fprintf(stderr, "open(\"%s\") failed: %s (errno %d)\n",
                argv[1], strerror(errno), errno);
        return 1;
    }

    /* keep the same permission bits as the source file */
    struct stat st;
    if (fstat(src, &st) == -1) {
        perror("fstat");
        close(src);
        return 1;
    }
    if (S_ISDIR(st.st_mode)) {
        fprintf(stderr, "%s is a directory, not a file\n", argv[1]);
        close(src);
        return 1;
    }

    /* 2. open / create destination file for writing (truncate if it exists) */
    int dst = open(argv[2], O_WRONLY | O_CREAT | O_TRUNC, st.st_mode & 0777);
    if (dst == -1) {
        fprintf(stderr, "open(\"%s\") failed: %s (errno %d)\n",
                argv[2], strerror(errno), errno);
        close(src);
        return 1;
    }

    /* 3. read from source and write to destination in blocks */
    char buf[BUF_SIZE];
    ssize_t n;
    long total = 0, calls = 0;

    while ((n = read(src, buf, BUF_SIZE)) > 0) {
        ssize_t done = 0;
        while (done < n) {                         /* handle partial writes */
            ssize_t w = write(dst, buf + done, n - done);
            if (w == -1) {
                perror("write");
                close(src);
                close(dst);
                return 1;
            }
            done += w;
        }
        total += n;
        calls++;
    }
    if (n == -1) {                                 /* read() error */
        perror("read");
        close(src);
        close(dst);
        return 1;
    }

    /* 4. close both files and check for errors */
    if (close(src) == -1) perror("close source");
    if (close(dst) == -1) {
        perror("close destination");
        return 1;
    }

    printf("Copied %ld bytes from '%s' to '%s' using %ld read() calls.\n",
           total, argv[1], argv[2], calls);
    return 0;
}
