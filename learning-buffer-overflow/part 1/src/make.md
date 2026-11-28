gcc -g -m32 -fno-stack-protector -z execstack -no-pie -D_FORTIFY_SOURCE=0 -O0 vuln.c -o vuln 
