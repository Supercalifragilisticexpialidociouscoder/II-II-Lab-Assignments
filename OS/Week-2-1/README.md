# Week 2(1) - File Permissions & Ownership

**Aim:** Inspect and change file permissions and ownership using ls -l, chmod (symbolic and octal), chown and umask, and explain the effect on read, write and execute access.

## Files

- [`permissions.sh`](permissions.sh)

## Output

**Inspecting permissions, chmod symbolic and octal**

![Inspecting permissions, chmod symbolic and octal](output/output_1.png)

**Effect of read, write and execute permissions**

![Effect of read, write and execute permissions](output/output_2.png)

**umask, chown and chgrp**

![umask, chown and chgrp](output/output_3.png)

## Observation

- r on a file allows reading it (cat failed without it); w allows modifying it (append failed without it); x allows running it (hello.sh ran only after chmod +x).
- On a directory, x is needed to enter it (cd failed) and r is needed to list it (ls failed).
- Octal values add up per class: r=4, w=2, x=1, so 755 = rwxr-xr-x, 644 = rw-r--r--, 600 = rw-------.
- umask removes bits from new files (666) and directories (777): umask 027 gave 640 / 750 and umask 077 gave 600.
- chown changes the owner (and group with owner:group); it needs superuser rights. chgrp changes the group to one the user belongs to.
