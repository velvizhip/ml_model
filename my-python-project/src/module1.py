from models import image_reasoning

class Module1:
    def task_one(self):
        return "Task one completed."
    def perform_task(self):
        # example method invoked by main
        print("Module1 is performing a generic task")
        # call demo script function
        image_reasoning.run_model()
    def task_two(self):
        return "Task two completed."