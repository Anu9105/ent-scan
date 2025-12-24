from setuptools import setup, find_packages

setup(
    name="ent-scan",
    version="1.0.0",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "ent-scan=ent_scan.cli:main"
        ]
    },
    install_requires=[],
    description="Enterprise-grade CLI vulnerability scanner",
    author="Your Name",
)
