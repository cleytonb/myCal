"""
Setup script for myCal - macOS Calendar CLI
"""

from setuptools import setup, find_packages

with open('README.md', 'r', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='mycal-cli',
    version='1.0.0',
    description='Command-line calendar management for macOS using EventKit',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='Your Name',
    author_email='your.email@example.com',
    url='https://github.com/yourusername/myCal',
    packages=find_packages(),
    install_requires=[
        'pyobjc-core>=10.0',
        'pyobjc-framework-EventKit>=10.0',
        'pyobjc-framework-Cocoa>=10.0',
    ],
    entry_points={
        'console_scripts': [
            'myCal=src.cli:main',
        ],
    },
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Intended Audience :: End Users/Desktop',
        'License :: OSI Approved :: MIT License',
        'Operating System :: MacOS :: MacOS X',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Topic :: Office/Business :: Scheduling',
        'Topic :: Utilities',
    ],
    python_requires='>=3.8',
    keywords='calendar macos eventkit cli command-line ical',
    platforms=['Darwin'],
)
