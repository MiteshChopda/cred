import os
import pexpect
import getpass

SECRET = ""
USER = os.getlogin()
PWD = os.getcwd()
print(PWD)


def get_secret_phrase():
    global SECRET
    SECRET = getpass.getpass("Enter your password: ")
    Confirm = getpass.getpass("Confirm your password: ")
    if not SECRET or SECRET != Confirm:
        print("please enter same password")
        get_secret_phrase()
    return


def doEnctypt():
    y = input("Do you want to enctypt file(s)?[y/n,y default]")
    if y.lower() == "n":
        return False
    return True


def get_non_age_files(flist: list[str]) -> list[str]:
    non_age_files = []
    for i in flist:
        if i.split(".")[-1] == "age":
            continue
        non_age_files.append(i)
    return non_age_files


def get_age_files(flist: list[str]) -> list[str]:
    age_files = []
    for i in flist:
        if i.split(".")[-1] == "age":
            age_files.append(i)

    return age_files


def enctypt_files():
    print("\nchoose files to encrypt")
    cwd_files = os.listdir(".")
    cwd_files = get_non_age_files(cwd_files)
    cwd_files = sorted(cwd_files)

    print("\n\t    (file name)")
    for i, file in enumerate(cwd_files):
        print(f"\t{i:>3} {file}")

    print(f"\n\t{"a: encrypt all":^15}\n\t{"n: select files":^15}\n", end="\n\t")

    choice = input("[a/n/q(abort)]:")
    sr_nums = None
    if choice.lower() == "n":
        sr_nums = input("\n\tenter numbers seperated by `,`\n\t>>>")
        if not sr_nums.replace(",", "").isnumeric():
            return
    for i, file in enumerate(cwd_files):
        if choice.lower() == "a":
            pass
        elif choice.lower() == "n" and sr_nums:
            # if sr_nums and not (str(i) in sr_nums.split(",")):
            selected = {int(x.strip()) for x in sr_nums.split(",")}
            if i not in selected:
                continue

        print(f"\tEncyting {file}...")
        output_file = file + ".age"
        child = pexpect.spawn(
            "age", ["-p", "-o", output_file, file], encoding="utf-8", timeout=30
        )
        child.expect("Enter passphrase")
        child.sendline(SECRET)
        child.expect("Confirm passphrase")
        child.sendline(SECRET)
        child.expect(pexpect.EOF)
        child.close()
        if child.exitstatus != 0:
            raise RuntimeError("Encryption failed")


def decrypt_files():
    print("\nchoose files to decrypt")
    cwd_files = os.listdir(".")
    cwd_files = get_age_files(cwd_files)
    cwd_files = sorted(cwd_files)

    print("\n\t    (file name)")
    for i, file in enumerate(cwd_files):
        print(f"\t{i:>3} {file}")

    print(f"\n\t{"a: decrypt all":^15}\n\t{"n: select files":^15}\n", end="\n\t")

    choice = input("[a/n/q(abort)]:")
    sr_nums = None
    if choice.lower() == "n":
        sr_nums = input("\n\tenter numbers seperated by `,`\n\t>>>")
        if not sr_nums.replace(",", "").isnumeric:
            return
    for i, file in enumerate(cwd_files):
        if choice.lower() == "a":
            pass
        elif choice.lower() == "n":
            if sr_nums and not (str(i) in sr_nums.split(",")):
                continue

        output_file = "".join(file.split(".")[:-1])
        child = pexpect.spawn(
            "age", ["-d", "-o", output_file, file], encoding="utf-8", timeout=30
        )
        child.expect("Enter passphrase")
        child.sendline(SECRET)
        child.expect(pexpect.EOF)
        child.close()
        if child.exitstatus != 0:
            raise RuntimeError("Decryption failed")


def welcome_message():
    print(f"Hello {USER}, Welcome back!")


def main():
    welcome_message()
    get_secret_phrase()
    if doEnctypt():
        enctypt_files()
    else:
        decrypt_files()


main()
