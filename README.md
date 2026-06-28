# West Matrix Sandbox Environment

This repository sets up a local Python sandbox environment for testing external financial and macroeconomic data APIs.

## Data Sources

This project connects to:

- FRED API for macroeconomic data
- Yahoo Finance through the `yfinance` Python package
- Alpha Vantage API for stock market data

## Setup

Create and activate the conda environment:

```bash
conda create -n westmatrix python=3.11 -y
conda activate westmatrix