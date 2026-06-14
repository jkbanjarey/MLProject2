from setuptools import setup, find_packages
from typing import List


def get_requirements(file_path:str)->List[str]:
    with open(file_path) as file:
        requirements = file.readlines()
        requirements = [req.strip() for req in requirements]

        if '-e .' in requirements:
            requirements.remove('-e .')
            
    return requirements


setup(
    name='mlproject',
    version='0.0.1',
    author='Jitendra Banjarey',
    author_email='jkbanjarey@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)