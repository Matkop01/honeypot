import os
import faker
import HoneypotTemplateGenerator_WIP


def generateSystem(user):
    currentDirectory = os.getcwd()
    # Safely create the root directory for our honeypot filesystem
    target_dir = os.path.join(currentDirectory, user.strip('/'))

    def ensure_path_exists(path):
        os.makedirs(path, exist_ok=True)

    ensure_path_exists(target_dir)
    print(f"Generating fake filesystem at: {target_dir}")

    fake = faker.Faker()

    def create_file(filePath):
        ensure_path_exists(os.path.dirname(filePath))
        with open(filePath, "w") as f:
            f.write(fake.text())

    learner = HoneypotTemplateGenerator_WIP.LinuxTemplateLearner()
    learner.load_memory()

    for item in learner.generate_template(50):
        # lstrip('/') ensures we don't accidentally write to the host's actual root on Linux
        full_path = os.path.join(target_dir, item.lstrip('/'))
        if item.endswith('/'):
            ensure_path_exists(full_path)
        else:
            create_file(full_path)


if __name__ == '__main__':
    generateSystem("/root")