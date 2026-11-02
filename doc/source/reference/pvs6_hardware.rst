SunPower Hardware Reference
===========================

This document provides a comprehensive overview of the devices that are part of
your SunPower Solar system:

- Solar Panels
- Microinverters
- Battery Storage
- Most importantly for us, the PVS6 (PV Supervisor 6)


Where I could find reliable information, this also includes the hardware
components, specifications, and technical details.

System Overview
---------------

The PVS6 is a sophisticated solar monitoring system that consists of multiple
hardware components working together to monitor, control, and optimize solar
power generation. The system is designed to provide real-time data collection,
remote monitoring capabilities, and intelligent control of solar equipment.

Core Components
---------------

Photovoltaic (PV) Panels
~~~~~~~~~~~~~~~~~~~~~~~~

SunPower residential and commercial PV systems are built around SunPower's own
high-efficiency panels, which feature Maxeon® solar cell technology.  These
panels are manufactured by Maxeon Solar Technologies (spun off from SunPower in
2020) and sold under the SunPower/Maxeon brand, using back-contact
monocrystalline cells for industry-leading efficiency and durability.

Microinverters
~~~~~~~~~~~~~~

The Enphase IQ7XS, IQ7AS and IQ7HS microinverters are designed to work with
SunPower PV Panels, and one or more models of those are installed in your system
directly to each panel.

Battery Storage Systems
~~~~~~~~~~~~~~~~~~~~~~~

The PVS6, according to SunPower's own documentation, only supports the SunPower
SunVault system through its HUB+ module.

.. note::

    I admit that I am confused by this because when I was signing the contract
    with a SunPower reseller, they offered several different battery storage
    systems, including (if I remember correctly) the SunVault an the Tesla
    Powerwall, among others.  Battery storage was hellishly expensive at the time
    (and still is, but it's getting better), so I had opted for no battery storage.

The SunPower SunVault supports lithium-ion batteries, specifically the 6.5kWh
LiFePO4 (Lithium Iron Phosphate) battery model. This type of battery is designed
for efficient energy storage and management in solar energy system.  It comes in
two sizes: the 13kWh and 26kWh.


PVS6 (PV Supervisor 6)
~~~~~~~~~~~~~~~~~~~~~~

The PVS6 serves as the central communication hub for the entire system.

**Key Features:**

- **Communication Protocols:** Supports multiple communication protocols including Modbus, Ethernet, and wireless connections
- **Data Processing:** Handles real-time data collection from connected devices
- **Remote Access:** Enables remote monitoring and control through web interfaces
- **Storage:** Local data storage for historical analysis and backup

**Technical Specifications:**

- **Processor:** ARM-based microcontroller for reliable operation
- **Memory:** eMMC Flash storage for firmware and data logging
- **Connectivity:** Ethernet port, USB ports, and wireless communication modules
- **Power Supply:** 12V DC or 24V DC operation with backup power options

Connectivity and Monitoring
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The PVS6 system integrates with microinverters, and provides systems to monitor power
generation and system performance.

**Monitoring Capabilities:**

- Real-time power output monitoring
- Efficiency tracking and performance analysis (not for consumers, only for SunStrong Management)
- Fault detection and alerting (not for consumers, only for SunStrong Management)
- Historical data collection for trend analysis (now behind a paywall)


**Monitoring Features:**

- State of charge (SOC) tracking
- Battery health and degradation monitoring
- Charge/discharge cycle optimization
- Temperature monitoring for safety

Sensor Network
~~~~~~~~~~~~~~

The PVS6 utilizes various sensors to collect environmental and system data.

**Environmental Sensors:**

- **Temperature Sensors:** Monitor inverter temperature

**System Sensors:**

- **Current Sensors:** Monitor electrical current flow
- **Voltage Sensors:** Track voltage levels throughout the system
- **Power Quality Sensors:** Measure power factor and harmonics

Communication Infrastructure
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The PVS6 employs multiple communication methods to ensure reliable data transmission and system control.

Wired Connections
~~~~~~~~~~~~~~~~~

**Ethernet Network:**

- High-speed data transmission for local networks
- TCP/IP protocol support for internet connectivity
- PoE (Power over Ethernet) capability for simplified installation

**Serial Communications:**

- RS-485 Modbus protocol for device communication
- USB connections for local configuration and data transfer

Wireless Communications
~~~~~~~~~~~~~~~~~~~~~~~

**Wi-Fi Connectivity:**

- 2.4GHz and 5GHz band support
- WPA2/WPA3 security protocols

**Cellular Connectivity:**

.. note::

    SunPower and now SunStrong Management used to provide cellular connectivity
    for the PVS6 as a backup for when interenet went down, or for remote locations
    with no internet access, but it is disabled as of April 2025.

- 4G/LTE modem support for remote locations
- SMS alerting capabilities
- Data plan management and optimization

**Bluetooth Low Energy (BLE):**

- Local device configuration
- Mobile app connectivity
- Short-range data transfer

Hardware Specification Details
------------------------------

Control Board Details
~~~~~~~~~~~~~~~~~~~~~

The PVS6 control board is the central processing unit that manages all system
operations and communications. Understanding the board's components and
capabilities is essential for system maintenance and troubleshooting.

**Control Board:**

- **Motherboard:** Akin to the Freescale i.MX6 UltraLite 14x14 EVK Board
- **CPU:** Freescale/NXP i.MX6 UltraLite single-core ARMv7-based microcontroller optimized for embedded applications.  Freescale is now part of NXP Semiconductors, so most datasheets can be found on the NXP website.
- **Architecture:** 32-bit RISC processor with integrated peripherals
- **Clock Speed:** 396MHz, Optimized for power efficiency and reliability
- **Operating System:**  a Yocto-style or Buildroot-style Linux distribution.  ``ConnMan`` handles the network interfaces and connectivity checks; ``systemd-timesyncd`` handles the time synchronization and logging; and ``D-Bus`` handles the inter-process communication among the various system services.  It seems to run Linux kernel version 4.9 series.
- **Operating Temperature:** -40°C to +120°C
- **RAM:** 2x Nanya1917 (1GB) Volatile memory for temporary data storage and system operations
- **Storage** Kingston EMMC04G-W627-MO6U (4GB) eMMC Flash storage for firmware, operating system, and data logging.  Later versions use Micron eMMC flash memory.
- **Optional Storage:** A specific 4GB `USB flash drive <https://www.digikey.com/en/products/detail/delkin-devices-inc/U404TQJGR-XN000-D/13882330>`_ can be inserted into one of the available USB ports to provide additional storage for firmware, operating system, and data logging; it's used as an overlay filesystem for the eMMC flash.  This is supported to address the eMMC flash exhastion issue, and will act like the RAM disk in that it will be used for data logging.  The vendor ID must be 0x105d (Delkin devices) and the product ID must be 0x0009 (4GB SLC USB 3.1 flash drive).  Not sure if this is necessary with the new firmware that uses RAM disk for data logging.
- **Backup Power:** 12V DC input for power -- this is what the DC 12V input on the PVS6 is for.  Can only be used if you have a battery storage system.  Otherwise you'll be getting power from the solar panels.

**Communication Interfaces:**

- **Ethernet Ports:** HW version 6.02 and earlier have 10/100 Mbps network connectivity for local and remote access. On-board ethernet switch, 2+1 (2 10/100BaseTX, one RMMI) port 10/100/1000 Mbps.  For HW version 6.02 and earlier this was a Micrel KSZ886SRLI, later versions use a Realtek RTL8363NB.  HW version 6.03 and later does not have any ethernet ports.
- **USB Ports:** Multiple USB 2.0 (3.1?) interfaces for configuration and data transfer (4 for the 6.02 version of the board, 3 for the 6.03 version)
- **Serial Ports:** RS-485 connections for device communication within the solar network.
- **WiFi** Integrated Wi-Fi, AP6398S module with Broadcom chipset.  2.4GHz and 5GHz Wi-Fi, 802.11a/b/g/n/ac.  Bluetooth 5.0 capable.
- **Cellular Modem:** 4G/LTE.  6.02 and earlier versions use a Quectel BG95, later versions use a Quectel BG96.
- **Bluetooth:** Bluetooth 4.0 Low Energy (BLE), Silicon Labs EFR32MG1.  Supports Zigbee, Thread, and Bluetooth LE.  Used for local device configuration and mobile app connectivity.

**Power Monitoring:**

Real-time power consumption and efficiency tracking.  This is done via the power
monitoring board, aka LIB (line input board) aka Sidecar (Part
820-00210-A01-000).  Communicates to the main board via a 50-mil 10-pin ribbon
cable.  See `PVS6 Notes
<https://gist.github.com/koleson/5c719620039e0282976a8263c068e85c>`_ for more
details.

**Security Features:**

- **Secure Boot:** Hardware-based secure boot process.
- **Access Control:** Multi-level access control and authentication


Physical Characteristics
~~~~~~~~~~~~~~~~~~~~~~~~

- **Material:** NEMA-rated enclosure for outdoor/indoor use, operating temperature range of -30°C to +85°C.
- **Protection:** IP65 rating for dust and weather resistance
- **Input Power:** .2 A, 35W.  Either 208 VAC (L-L) CAT III 50/60 Hz, 0.2 A, 35 W; or 240 VAC (L-L) from a split-phase three-wire system CAT III, 50/60 Hz, 0.2 A, 35 W.  Presumably this is for when use use the PV system as a power source for the PV6.

Environmental Considerations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Operating Range:** -30°C to +60°C
- **Storage Range:** -50°C to +85°C
- **Humidity:** 5% to 95% non-condensing humidity
- **Altitude:** 0 to 2000 meters
- **Enclosure:** NEMA Type 3R

**EMC Compliance:**

- **Immunity:** EN 61000-4-2, EN 61000-4-3, EN 61000-4-4
- **Emissions:** EN 55022 Class A, EN 61000-3-2, EN 61000-3-3
- **Safety:** UL 61010-1, IEC 61010-1

Environmental Safety
~~~~~~~~~~~~~~~~~~~~

**Weather Protection:**

- Proper enclosure selection for environmental conditions
- Regular inspection of weather seals and gaskets
- Protection from extreme temperatures and humidity

**Wildlife Protection:**

- Enclosure design to prevent animal access
- Cable protection from rodent damage
- Regular inspection for signs of wildlife activity

Compliance and Certifications
-----------------------------

Industry Standards
~~~~~~~~~~~~~~~~~~

**Electrical Standards:**

- UL 1741 for grid-tied inverters
- IEEE 1547 for interconnection standards
- NEC compliance for electrical installations

**Communication Standards:**

- FCC compliance for wireless communications. This device complies with Part 15 of the FCC Rules.
- Modbus RTU/TCP protocol compliance
- IEEE 802.11 a/b/c/g/n/ac for Ethernet communications
- IEC 61850 for power system communications

**Safety Certifications:**

- UL listed to UL 61010 and UL 50 for outdoor use.

Regional Requirements
~~~~~~~~~~~~~~~~~~~~~

**North America:**

- UL listed to UL 61010 and UL 50 for outdoor use.
- State-specific solar interconnection requirements
- Salt mist corrosion testing: IEC 61701 Severity 6 (for PV panels)
- Ammonia Corrosion Resistance: IEC 62716 Concentration: 6,667ppm (for PV panels)

**International:**

- IEC 61215 Edition 2-2005 and Edition 3-2016 (for PV panels)
- IEC 61701 Severity 6 for salt mist corrosion testing (for PV panels)
- IEC 62716 Concentration: 6,667ppm for ammonia corrosion resistance (for PV panels)
- Local electrical code compliance
- Import/export certification requirements

eMMC Write Exhaustion Issues
----------------------------

The PVS6 system uses eMMC flash storage for data logging and system operations.
eMMC flash memory stores data in "pages" of memory, and has a limited number of
write cycles per page before the page begins to degrade and eventually fails and
can no longer be used.  This limitation can become a significant concern in
systems that continuously log data.

**Understanding the Problem:**

- **Write Cycle Limits:** eMMC flash memory typically supports 3,000 to 10,000 write cycles per memory block.
- **Continuous Logging:** Solar monitoring systems generate large amounts of data that must be stored continuously.
- **System Impact:** When eMMC write cycles are exhausted, the system may experience data corruption, boot failures, or complete system failure.
- **Performance Degradation:** As eMMC approaches its write limit, write operations become slower and less reliable.

**Historical Issues:**

Early PVS6 firmware versions wrote data directly to eMMC storage for every data
point, which could lead to premature eMMC failure since the MQTT broker (which
sent its data to an AWS IoT endpoint) was polling the PVS6 every 10 seconds.

**Firmware Improvements:**

PVS6 firmware version 2025.04 (build 61829) and later have addressed this issue
by implementing the following changes:

- **RAM Disk Implementation:** Data is now stored in a RAM disk (volatile memory) during normal operation.
- **Batch Writing:** Data is flushed to eMMC storage only occasionally, reducing write frequency dramatically.
- **Optimized Storage:** More efficient data compression and storage algorithms.
- **Wear Leveling:** Improved wear leveling algorithms to distribute writes more evenly across memory blocks.

**Benefits of the New Approach:**

- **Extended Lifespan:** Dramatically reduced eMMC write cycles extend the system's operational life.
- **Improved Performance:** RAM-based storage provides faster read/write operations.
- **Better Reliability:** Reduced risk of data corruption and system failures.
- **Cost Savings:** Longer system lifespan reduces replacement costs.

**Best Practices:**

- Update to firmware version 2025.04 or later when available
- Avoid excessive polling or data collection that could bypass the new optimizations (not sure if this is still an issue)
- Monitor system health indicators for any signs of storage degradation (don't know how to do this)

Definitions
-----------

This section defines key technical terms used throughout this documentation to
help readers understand the hardware specifications and capabilities.

Modbus
    A communication protocol commonly used in industrial automation and solar
    monitoring systems. It allows devices to exchange information over serial
    lines or Ethernet networks. Modbus is widely supported and enables the PVS6
    to communicate with various solar equipment like inverters, meters, and
    sensors.

eMMC Flash Storage
    Embedded MultiMediaCard (eMMC) is a type of flash memory storage that combines flash memory chips with a built-in controller. It provides reliable, high-speed storage for the PVS6 system's firmware, operating system, and data logging. eMMC storage is more robust than traditional SD cards and is designed for embedded applications.

Microinverter
    A small inverter that converts DC power from a single solar panel to AC power. Unlike traditional string inverters that handle multiple panels, each microinverter is attached to an individual solar panel. This design provides better performance when panels are partially shaded and allows for panel-level monitoring.  This is typically the type of inverter that SunPower used in their panels.

RS-485
    A standard for serial communication that allows multiple devices to communicate over long distances using a single twisted pair of wires. RS-485 is commonly used in industrial and solar applications because it can support multiple devices on the same network and is resistant to electrical noise and interference.

NEMA
    National Electrical Manufacturers Association, an organization that sets standards for electrical equipment. NEMA ratings indicate the level of protection an enclosure provides against environmental factors like dust, water, and corrosion. Common ratings include NEMA 1 (indoor use) and NEMA 4 (outdoor use with water protection).

IP65 Rating
    An International Protection (IP) rating that indicates the level of protection an enclosure provides against dust and water. IP65 means the device is "dust-tight" (completely protected against dust) and protected against low-pressure water jets from any direction. This rating ensures the PVS6 can operate reliably in outdoor environments.

EMC Compliance
    Electromagnetic Compatibility (EMC) compliance ensures that electronic equipment can operate properly in its electromagnetic environment without causing interference to other devices. EMC standards include immunity to electromagnetic interference and limits on electromagnetic emissions. Compliance with EMC standards is required for most electrical equipment to be sold and installed legally.

RAM Disk
    A portion of computer RAM (Random Access Memory) that is used as if it were a disk drive. RAM disks provide extremely fast read and write access since they use volatile memory instead of slower storage devices like hard drives or flash memory. In the PVS6 system, RAM disks are used to temporarily store data before it is periodically written to eMMC storage, reducing wear on the flash memory.

UL
    Underwriters Laboratories, a global safety certification company that tests and certifies products for safety compliance. UL certification indicates that a product has been tested and meets specific safety standards. UL listing is widely recognized in North America and is often required for electrical equipment to be sold or installed legally.

CSA
    Canadian Standards Association, now known as CSA Group, is a standards organization that develops standards and provides testing and certification services. CSA certification is required for electrical equipment sold in Canada and is recognized throughout North America. CSA standards ensure products meet Canadian safety and performance requirements.

FCC
    Federal Communications Commission, a U.S. government agency that regulates
    interstate and international communications. FCC compliance is required for
    electronic devices that emit radio frequency energy, including wireless
    communication equipment. FCC certification ensures that devices do not cause
    harmful interference and can operate properly in their intended environment.

IEC
    International Electrotechnical Commission, an international standards
    organization that prepares and publishes international standards for
    electrical, electronic, and related technologies. IEC standards are widely
    adopted globally and provide a common framework for electrical equipment
    safety, performance, and compatibility. IEC certification ensures products
    meet international safety and quality requirements.

ARM
    Advanced RISC Machine, a family of reduced instruction set computing (RISC)
    architectures for computer processors. ARM processors are widely used in
    embedded systems, mobile devices, and IoT applications due to their power
    efficiency, performance, and cost-effectiveness. The PVS6 uses an ARM-based
    processor for its control operations.

Yocto
    An open-source project that provides templates, tools, and methods to create
    custom Linux-based systems for embedded products regardless of hardware
    architecture. The Yocto Project is not a Linux distribution, but rather a
    build system that allows developers to create their own custom Linux
    distributions. It's particularly popular for embedded systems like the PVS6
    because it provides fine-grained control over the operating system
    components, security features, and system optimization. The Yocto Project
    includes tools like BitBake (the build engine), OpenEmbedded Core (the build
    system), and various layers for different hardware platforms and software
    components. For more information, visit the `Yocto Project website
    <https://www.yoctoproject.org/>`_ and the `Yocto Project documentation
    <https://docs.yoctoproject.org/>`_.

Bluetooth
    A wireless technology standard for exchanging data between devices over
    short distances using short-wavelength UHF radio waves. Bluetooth enables
    wireless communication between the PVS6 and nearby devices like smartphones
    or tablets for configuration and monitoring purposes.

Bluetooth LE (Low Energy)
    A power-efficient variant of Bluetooth technology designed for devices that
    need to operate for extended periods on battery power. Bluetooth LE uses
    less power than classic Bluetooth while maintaining the ability to
    communicate with other devices. The PVS6 uses Bluetooth LE for local device
    configuration and mobile app connectivity.

Ethernet Switch
    A networking device that connects multiple devices on a computer network by
    using packet switching to receive, process, and forward data to the
    destination device. The PVS6 includes an on-board Ethernet switch to manage
    network connectivity between multiple devices in the solar monitoring
    system.

RMMI
    Reduced Media Independent Interface, a simplified version of the Media
    Independent Interface (MII) used in Ethernet networking. RMMI is used in
    embedded systems to connect Ethernet controllers to physical layer
    transceivers with reduced pin count and complexity.

10/100BaseTX
    An Ethernet standard that supports data transmission rates of 10 Mbps and
    100 Mbps over twisted pair copper cables. The "TX" indicates it uses twisted
    pair cabling, and the "10/100" indicates it can operate at either 10 or 100
    megabits per second. The PVS6 uses 10/100BaseTX for its Ethernet
    connectivity.

References
----------

- `PVS6 Notes <https://gist.github.com/koleson/5c719620039e0282976a8263c068e85c>`_ Github gist by Kiel Kolson, retrieved 2025-07-17.  This was extremely helpful in understanding the PVS6 hardware and firmware.
- `PVS6 Residential Installation Quick Start Guide <https://fcc.report/FCC-ID/YAW539848-Z/6022544.pdf>`_: A guide to installing the PVS6 in a residential setting.
- `SunPower Saftey and Installation Instructions for Europe, Asia, Latin America and Africa; Document 001‐15497 Rev S <https://sunpowerglobal.com/int/sites/default/files/2020-01/001-15497_REVS%20English%20Version.pdf>`_
