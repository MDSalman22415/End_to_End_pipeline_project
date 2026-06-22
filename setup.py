from setuptools import find_packages, setup
from typing import List

HYPHONE_E_DOT = '-e .'


def get_requriments(filepath: str) -> List[str]:
    requirements = []

    with open(filepath) as file_obj:
        requirements = file_obj.readlines()
        requirements = [i.replace("\n", "")for i in requirements]
        

        if HYPHONE_E_DOT in requirements:
            requirements.remove(HYPHONE_E_DOT)



setup(name="ML_Pipline_project",
      version='0.0.1',
      description='Machine Learning pipeline project',
      author='Salman khan',
      author_email='mdsalmankhan41868@gmail.com',
      packages=find_packages(),
      install_requires=get_requriments('requirements.txt')
)