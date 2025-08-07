from setuptools import setup, find_packages

setup(
    name='tristateBoolBool',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'sympy>=1.12',
    ],
    author='Your Name',
    description='A 3-state Boolean logic package with support for ambiguity and symbolic math.',
    keywords=['boolean', logic', 'maybe', 'perchance', 'symbolic', 'sympy'],
)
