from setuptools import setup, find_packages

setup(
    name="kalshi-market-intelligence",
    version="1.0.0",
    author="Michael Miller",
    description="Real-time Kalshi prediction market monitoring with alerts",
    url="https://github.com/MTM077/kalshi-market-intelligence",
    packages=find_packages(),
    install_requires=[
        "requests>=2.28.0",
        "pandas>=1.5.0",
        "python-telegram-bot>=20.0",
    ],
    python_requires=">=3.8",
)
