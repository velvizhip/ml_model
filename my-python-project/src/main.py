def main():
    import sys

    print("App is running. Checking for module arguments...")

    # Decide which modules to load based on command-line arguments
    if len(sys.argv) > 1 and sys.argv[1] == "module1":
        from module1 import Module1
        from utils.helper import helper_function

        module_instance = Module1()
        module_instance.perform_task()
        helper_function()
    elif len(sys.argv) > 1 and sys.argv[1] == "module2":
        from module2 import compute_square
        result = compute_square(5)
        print(f"Computed square: {result}")
    else:
        print("No specific module requested. Pass 'module1' or 'module2' as an argument.")

if __name__ == "__main__":
    main()