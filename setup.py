
from setuptools import setup, find_packages

hyphen_e_dot = '-e .'


def get_requirements(file_path: str) -> list[str]:
    '''
    This function will return the list of requirements
    '''

    requirements = []

    with open(file_path) as file_obj:
        requirements = file_obj.readlines()

        requirements = [
            req.strip() for req in requirements
            if req.strip()
        ]

        if hyphen_e_dot in requirements:
            requirements.remove(hyphen_e_dot)

    return requirements


setup(
    name='ai-projects',
    version='0.0.1',
    description='A collection of AI projects',
    author='Dharani Gandhipathy',
    author_email='dharanig977@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt'),
)
