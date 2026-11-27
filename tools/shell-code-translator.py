from pwn import *
# shell code translator
context.update(arch="amd64", os="linux")
sc = asm(shellcraft.execve("/usr/bin/fish", ["/usr/bin/fish", "-i"]))

print("".join(f"\\x{b:02x}" for b in sc))