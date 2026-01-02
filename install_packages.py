#!/usr/bin/env python3
"""
Package Installer Script
Installs packages without requiring a requirements.txt file
"""

import subprocess
import sys
import pkg_resources

# Define packages to install
PACKAGES = [
    'streamlit==1.40.1',
    'pandas==2.0.3',
    'numpy==1.24.3',
    'scikit-learn==1.3.2',
    'tensorflow==2.13.0',
    'keras==2.13.1',
    'matplotlib==3.7.3',
    'plotly==6.5.0',
    'requests==2.32.4',
    'beautifulsoup4==4.14.2',
    'yfinance==0.2.66',
    'nltk==3.9.1',
    'textblob==0.18.0.post0',
    'tweepy==4.14.0',
    'feedparser==6.0.12',
    'newsapi==0.1.1',
    'lxml==5.4.0',
    'python-dotenv==1.0.1',
    'joblib==1.4.2'
]

def get_installed_packages():
    """Get list of currently installed packages"""
    installed_packages = {pkg.key for pkg in pkg_resources.working_set}
    return installed_packages

def install_packages(packages):
    """Install specified packages using pip"""
    installed = get_installed_packages()
    
    packages_to_install = []
    for package in packages:
        # Handle package names with extras or versions
        package_name = package.split('[')[0].split('>=')[0].split('==')[0].split('<')[0].lower()
        
        if package_name not in installed:
            packages_to_install.append(package)
        else:
            print(f"✓ {package_name} is already installed")
    
    if packages_to_install:
        print(f"\nInstalling {len(packages_to_install)} package(s)...\n")
        try:
            subprocess.check_call([
                sys.executable, '-m', 'pip', 'install', '--upgrade'
            ] + packages_to_install)
            print("\n✓ All packages installed successfully!")
        except subprocess.CalledProcessError as e:
            print(f"✗ Error installing packages: {e}")
            sys.exit(1)
    else:
        print("All packages are already installed!")

def install_custom_packages(package_list):
    """Install custom list of packages"""
    print(f"Installing {len(package_list)} package(s)...\n")
    try:
        subprocess.check_call([
            sys.executable, '-m', 'pip', 'install', '--upgrade'
        ] + package_list)
        print("\n✓ Custom packages installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing packages: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Install custom packages from command line arguments
        print("Installing custom packages...")
        install_custom_packages(sys.argv[1:])
    else:
        # Install predefined packages
        print("Stock Prediction Web App - Package Installer")
        print("=" * 50)
        print(f"Checking {len(PACKAGES)} package(s)...\n")
        install_packages(PACKAGES)
