import os

from setuptools import setup

about = {}
here = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(here, 'zillow_api', '__version__.py'), 'r', encoding='utf-8') as f:
    exec(f.read(), about)
with open(os.path.join(here, 'README.md'), 'r', encoding='utf-8') as f:
    readme = f.read()

setup(
    name='zillow-api-s',
    version=about['__version__'],
    description='Zillow API client for Python: search listings and get property details as JSON',
    long_description=readme,
    long_description_content_type='text/markdown',
    keywords='zillow, zillow api, zillow scraper, real estate, hasdata, web scraping',
    project_urls={
        'Homepage': 'https://hasdata.com/apis/zillow-api?utm_source=github&utm_medium=syndication&utm_campaign=zillow-api-python',
        'Documentation': 'https://docs.hasdata.com/apis/zillow/listing?utm_source=github&utm_medium=syndication&utm_campaign=zillow-api-python',
        'Source': 'https://github.com/HasData/zillow-api-python',
    },
    author='HasData',
    author_email='info@hasdata.com',
    license='MIT',
    packages=['zillow_api'],
    classifiers=[
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Topic :: Software Development :: Libraries :: Python Modules',
    ],
    python_requires='>=3.8',
    install_requires=['requests'],
)
