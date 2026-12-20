# Week 3(2) - File I/O System Calls

**Aim:** Write a program that copies a file using the I/O system calls open(), read(), write() and close(), and handles errors returned by each call.

## Files

- [`mycp.c`](mycp.c)

## Output

**Compiling, copying files and error handling**

![Compiling, copying files and error handling](output/output_1.png)

## Observation

- open() returns a file descriptor (3 for the source, 4 for the destination, as seen in strace). O_CREAT|O_TRUNC creates or empties the destination file.
- read() returns the number of bytes read and 0 at end of file; the 1 MB file needed 245 reads with a 4096-byte buffer. write() is looped to handle partial writes.
- Every call's return value is checked. On -1 the program prints strerror(errno): missing file (errno 2), no permission (errno 13), invalid destination folder, directory as source, and wrong arguments.
- close() releases both descriptors. cmp confirms the copy is identical to the original.
