from setuptools import setup, find_packages

setup(
    name = "My_Package",
    version = "0.1",
    license = "MIT",
    packages=find_packages(exclude=["tests*"]),
    description="EDSA example python package",
    long_description=open('README.md').read(),
    install_requires=['numpy'],
    url='https://github.com/yohanan408/My_Package',
    author="John Njuguna",
    author_email="jn263954@gmail.com"
)