from setuptools import setup, find_packages
setup(name='solana-account-inspector', version='1.0.0', packages=find_packages(),
    install_requires=['requests>=2.28', 'rich>=13.0', 'click>=8.0'],
    entry_points={'console_scripts': ['sol-inspect=inspector.cli:main']}, author='Kabutoxyz',
    description='Inspect Solana accounts in detail', python_requires='>=3.9')
