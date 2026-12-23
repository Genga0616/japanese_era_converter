# SPDX-FileCopyrightText: 2026 Genga Ueda
# SPDX-License-Identifier: BSD-3-Clause

from setuptools import find_packages, setup

package_name = 'japanese_era_converter'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Genga Ueda',
    maintainer_email='s25c1008bz@chibatech.ac.com',
    description='Convert Western year to Japanese era via ROS 2 topics.',
    license='BSD-3-Clause',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'era_converter_node = japanese_era_converter.era_converter_node:main',
        ],
    },
)
