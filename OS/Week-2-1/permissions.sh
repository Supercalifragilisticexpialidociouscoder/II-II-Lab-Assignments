#!/bin/bash
# OS Lab - Week 2(1): Inspect and change file permissions and ownership
#
# ls -l output :  -rwxr-xr--  1  owner  group  size  date  name
#                 |\_/\_/\_/
#                 | u  g  o      u = user(owner), g = group, o = others
#                 file type (- file, d directory)
#
# Effect of permissions          FILE                     DIRECTORY
#   r (read,    4)        view contents (cat)        list entries (ls)
#   w (write,   2)        modify / append            create / delete files in it
#   x (execute, 1)        run as program/script      enter it (cd) / access files
#
# Octal: add values per class -> 7=rwx 6=rw- 5=r-x 4=r-- 0=---
# umask: bits REMOVED from default 666 (files) / 777 (dirs)
#        umask 022 -> files 644, dirs 755 ; umask 027 -> files 640, dirs 750

# ---------- inspect ----------
umask                         # current mask (octal)
umask -S                      # current mask (symbolic)
touch report.txt; mkdir project
ls -l                         # permissions, owner, group
stat -c "%A  %a  %U:%G  %n" report.txt project

# ---------- chmod : symbolic mode ----------
chmod u+x report.txt          # add execute for owner
chmod g-w,o-r report.txt      # remove write from group, read from others
chmod a=r report.txt          # everyone read-only
chmod ugo+rw report.txt       # read+write for all

# ---------- chmod : octal mode ----------
chmod 755 report.txt          # rwxr-xr-x
chmod 644 report.txt          # rw-r--r--
chmod 600 report.txt          # rw-------
chmod 750 project             # rwxr-x---

# ---------- effect of r, w, x ----------
echo "Q1 sales: 1200 units" > report.txt
chmod u-r report.txt;  cat report.txt                 # no read  -> Permission denied
chmod u+r,u-w report.txt; echo "new line" >> report.txt   # no write -> denied
chmod u+w report.txt
printf '#!/bin/bash\necho Hello from script\n' > hello.sh
./hello.sh                                            # no execute -> denied
chmod +x hello.sh; ./hello.sh                         # now runs
chmod u-x project; cd project                         # no x on dir -> cannot enter
chmod u-r,u+x project; ls project                     # no r on dir -> cannot list
chmod 755 project

# ---------- umask ----------
umask 027; touch secret.txt; mkdir private            # -> 640 / 750
umask 077; touch topsecret.txt                         # -> 600
umask 022

# ---------- ownership : chown / chgrp ----------
sudo chown rahul report.txt                            # change owner
sudo chown rahul:oslab hello.sh                        # change owner and group
chgrp oslab project                                    # change group only
sudo chown abhiram:abhiram report.txt hello.sh         # restore
ls -l
