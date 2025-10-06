import subprocess
import sys
from colorama import Fore, Back, Style
from traceback_interpreter import TracebackInterpreter, WrappedTraceback

ITALIC = "\x1b[3m"

def main():
    executable = 'gcc'
    parameters = sys.argv[1:] + ["-fdiagnostics-color=always"]
    process = subprocess.run([executable] + parameters, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    result = process.stdout.decode('utf-8')
    if result:
        interpreter = TracebackInterpreter()
        print(ITALIC + "It seems you've encountered an error. Here's the traceback:" + Style.RESET_ALL)
        print(result)
        print(ITALIC + "Let me think for a bit...")

        wrapped_traceback: WrappedTraceback = interpreter.interpret(result)

        print(ITALIC + Fore.YELLOW + wrapped_traceback.acknowledgement)
        print(ITALIC + Fore.GREEN + wrapped_traceback.supportive_suggestion)
        print(Style.RESET_ALL)
    else:
        print(Fore.GREEN + "Compilation was successful!")

if __name__ == "__main__":
    main()
