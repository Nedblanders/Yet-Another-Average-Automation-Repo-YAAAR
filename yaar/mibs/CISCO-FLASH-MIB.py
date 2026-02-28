# SNMP MIB module (CISCO-FLASH-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FLASH-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:28:47 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(Percent,) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "Percent")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(PhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex")

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DateAndTime,
 DisplayString,
 InstancePointer,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "InstancePointer",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoFlashMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10)
)
if mibBuilder.loadTexts:
    ciscoFlashMIB.setRevisions(
        ("2018-08-14 00:00",
         "2013-08-06 00:00",
         "2011-03-16 00:00",
         "2009-06-03 00:00",
         "2008-12-08 00:00",
         "2007-03-21 00:00",
         "2006-11-08 00:00",
         "2005-06-01 00:00",
         "2005-01-28 00:00",
         "2004-03-18 00:00",
         "2003-04-23 00:00",
         "2003-01-31 12:34",
         "2002-04-01 00:00",
         "2002-01-25 00:00",
         "2002-01-22 00:00",
         "2001-02-21 12:34",
         "1998-08-27 00:00",
         "1996-04-17 00:00",
         "1995-10-18 00:00",
         "1995-08-15 00:00",
         "1995-04-29 00:00",
         "1995-01-13 00:00")
    )
if mibBuilder.loadTexts:
    ciscoFlashMIB.setLastUpdated("201308060000Z")
if mibBuilder.loadTexts:
    ciscoFlashMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFlashMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoFlashMIB.setDescription("Added new object ciscoFlashDeviceChangeExtTrap Added new object ciscoFlashDeviceInsertedExtNotif Added new object ciscoFlashDeviceRemovedExtNotif to support flash devices of sizes greater than 4 GB")


# Types definitions


# TEXTUAL-CONVENTIONS



class ChecksumString(TextualConvention, OctetString):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Represents the checksum of a file."


class FlashFileType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("config", 2),
          ("image", 3),
          ("directory", 4),
          ("crashinfo", 5))
    )

    if mibBuilder.loadTexts:
        description = "File types for files in a flash. unknown - file type is not one of the following. config - configuration file like startup configuration or running configuration. image - image file. directory - directory entry. crashinfo - file containing crashinfo."


# MIB Managed Objects in the order of their OIDs

_CiscoFlashMIBObjects_ObjectIdentity = ObjectIdentity
ciscoFlashMIBObjects = _CiscoFlashMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1)
)
_CiscoFlashDevice_ObjectIdentity = ObjectIdentity
ciscoFlashDevice = _CiscoFlashDevice_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1)
)
_CiscoFlashDevicesSupported_Type = Unsigned32
_CiscoFlashDevicesSupported_Object = MibScalar
ciscoFlashDevicesSupported = _CiscoFlashDevicesSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 1),
    _CiscoFlashDevicesSupported_Type()
)
ciscoFlashDevicesSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDevicesSupported.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDevicesSupported.setDescription("Number of Flash devices supported by the system. If the system does not support any Flash devices, this MIB will not be loaded on that system. The value of this object will therefore be atleast 1.")
_CiscoFlashDeviceTable_Object = MibTable
ciscoFlashDeviceTable = _CiscoFlashDeviceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceTable.setDescription("Table of Flash device properties for each initialized Flash device. Each Flash device installed in a system is detected, sized, and initialized when the system image boots up. For removable Flash devices, the device properties will be dynamically deleted and recreated as the device is removed and inserted. Note that in this case, the newly inserted device may not be the same as the earlier removed one. The ciscoFlashDeviceInitTime object is available for a management station to determine the time at which a device was initialized, and thereby detect the change of a removable device. A removable device that has not been installed will also have an entry in this table. This is to let a management station know about a removable device that has been removed. Since a removed device obviously cannot be sized and initialized, the table entry for such a device will have ciscoFlashDeviceSize equal to zero, and the following objects will have an indeterminate value: ciscoFlashDeviceMinPartitionSize, ciscoFlashDeviceMaxPartitions, ciscoFlashDevicePartitions, and ciscoFlashDeviceChipCount. ciscoFlashDeviceRemovable will be true to indicate it is removable.")
_CiscoFlashDeviceEntry_Object = MibTableRow
ciscoFlashDeviceEntry = _CiscoFlashDeviceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1)
)
ciscoFlashDeviceEntry.setIndexNames(
    (0, "CISCO-FLASH-MIB", "ciscoFlashDeviceIndex"),
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceEntry.setDescription("An entry in the table of flash device properties for each initialized flash device. Each entry can be randomly accessed by using ciscoFlashDeviceIndex as an index into the table. Note that removable devices will have an entry in the table even when they have been removed. However, a non-removable device that has not been installed will not have an entry in the table.")


class _CiscoFlashDeviceIndex_Type(Unsigned32):
    """Custom type ciscoFlashDeviceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CiscoFlashDeviceIndex_Type.__name__ = "Unsigned32"
_CiscoFlashDeviceIndex_Object = MibTableColumn
ciscoFlashDeviceIndex = _CiscoFlashDeviceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 1),
    _CiscoFlashDeviceIndex_Type()
)
ciscoFlashDeviceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoFlashDeviceIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceIndex.setDescription("Flash device sequence number to index within the table of initialized flash devices. The lowest value should be 1. The highest should be less than or equal to the value of the ciscoFlashDevicesSupported object.")


class _CiscoFlashDeviceSize_Type(Unsigned32):
    """Custom type ciscoFlashDeviceSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CiscoFlashDeviceSize_Type.__name__ = "Unsigned32"
_CiscoFlashDeviceSize_Object = MibTableColumn
ciscoFlashDeviceSize = _CiscoFlashDeviceSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 2),
    _CiscoFlashDeviceSize_Type()
)
ciscoFlashDeviceSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceSize.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceSize.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoFlashDeviceSize.setDescription("Total size of the Flash device. For a removable device, the size will be zero if the device has been removed. If the total size of the flash device is greater than the maximum value reportable by this object then this object should report its maximum value(4,294,967,295) and ciscoFlashDeviceSizeExtended must be used to report the flash device's size.")


class _CiscoFlashDeviceMinPartitionSize_Type(Unsigned32):
    """Custom type ciscoFlashDeviceMinPartitionSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CiscoFlashDeviceMinPartitionSize_Type.__name__ = "Unsigned32"
_CiscoFlashDeviceMinPartitionSize_Object = MibTableColumn
ciscoFlashDeviceMinPartitionSize = _CiscoFlashDeviceMinPartitionSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 3),
    _CiscoFlashDeviceMinPartitionSize_Type()
)
ciscoFlashDeviceMinPartitionSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceMinPartitionSize.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceMinPartitionSize.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoFlashDeviceMinPartitionSize.setDescription("This object will give the minimum partition size supported for this device. For systems that execute code directly out of Flash, the minimum partition size needs to be the bank size. (Bank size is equal to the size of a chip multiplied by the width of the device. In most cases, the device width is 4 bytes, and so the bank size would be four times the size of a chip). This has to be so because all programming commands affect the operation of an entire chip (in our case, an entire bank because all operations are done on the entire width of the device) even though the actual command may be localized to a small portion of each chip. So when executing code out of Flash, one needs to be able to write and erase some portion of Flash without affecting the code execution. For systems that execute code out of DRAM or ROM, it is possible to partition Flash with a finer granularity (for eg., at erase sector boundaries) if the system code supports such granularity. This object will let a management entity know the minimum partition size as defined by the system. If the system does not support partitioning, the value will be equal to the device size in ciscoFlashDeviceSize. The maximum number of partitions that could be configured will be equal to the minimum of ciscoFlashDeviceMaxPartitions and (ciscoFlashDeviceSize / ciscoFlashDeviceMinPartitionSize). If the total size of the flash device is greater than the maximum value reportable by this object then this object should report its maximum value(4,294,967,295) and ciscoFlashDeviceMinPartitionSizeExtended must be used to report the flash device's minimum partition size.")
_CiscoFlashDeviceMaxPartitions_Type = Unsigned32
_CiscoFlashDeviceMaxPartitions_Object = MibTableColumn
ciscoFlashDeviceMaxPartitions = _CiscoFlashDeviceMaxPartitions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 4),
    _CiscoFlashDeviceMaxPartitions_Type()
)
ciscoFlashDeviceMaxPartitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceMaxPartitions.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceMaxPartitions.setDescription("Max number of partitions supported by the system for this Flash device. Default will be 1, which actually means that partitioning is not supported. Note that this value will be defined by system limitations, not by the flash device itself (for eg., the system may impose a limit of 2 partitions even though the device may be large enough to be partitioned into 4 based on the smallest partition unit supported). On systems that execute code out of Flash, partitioning is a way of creating multiple file systems in the Flash device so that writing into or erasing of one file system can be done while executing code residing in another file system. For systems executing code out of DRAM, partitioning gives a way of sub-dividing a large Flash device for easier management of files.")


class _CiscoFlashDevicePartitions_Type(Unsigned32):
    """Custom type ciscoFlashDevicePartitions based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CiscoFlashDevicePartitions_Type.__name__ = "Unsigned32"
_CiscoFlashDevicePartitions_Object = MibTableColumn
ciscoFlashDevicePartitions = _CiscoFlashDevicePartitions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 5),
    _CiscoFlashDevicePartitions_Type()
)
ciscoFlashDevicePartitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDevicePartitions.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDevicePartitions.setDescription("Flash device partitions actually present. Number of partitions cannot exceed the minimum of ciscoFlashDeviceMaxPartitions and (ciscoFlashDeviceSize / ciscoFlashDeviceMinPartitionSize). Will be equal to at least 1, the case where the partition spans the entire device (actually no partitioning). A partition will contain one or more minimum partition units (where a minimum partition unit is defined by ciscoFlashDeviceMinPartitionSize).")


class _CiscoFlashDeviceChipCount_Type(Integer32):
    """Custom type ciscoFlashDeviceChipCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_CiscoFlashDeviceChipCount_Type.__name__ = "Integer32"
_CiscoFlashDeviceChipCount_Object = MibTableColumn
ciscoFlashDeviceChipCount = _CiscoFlashDeviceChipCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 6),
    _CiscoFlashDeviceChipCount_Type()
)
ciscoFlashDeviceChipCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceChipCount.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceChipCount.setDescription("Total number of chips within the Flash device. The purpose of this object is to provide information upfront to a management station on how much chip info to expect and possibly help double check the chip index against an upper limit when randomly retrieving chip info for a partition.")


class _CiscoFlashDeviceName_Type(DisplayString):
    """Custom type ciscoFlashDeviceName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CiscoFlashDeviceName_Type.__name__ = "DisplayString"
_CiscoFlashDeviceName_Object = MibTableColumn
ciscoFlashDeviceName = _CiscoFlashDeviceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 7),
    _CiscoFlashDeviceName_Type()
)
ciscoFlashDeviceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceName.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoFlashDeviceName.setDescription("Flash device name. This name is used to refer to the device within the system. Flash operations get directed to a device based on this name. The system has a concept of a default device. This would be the primary or most used device in case of multiple devices. The system directs an operation to the default device whenever a device name is not specified. The device name is therefore mandatory except when the operation is being done on the default device, or, the system supports only a single Flash device. The device name will always be available for a removable device, even when the device has been removed.")


class _CiscoFlashDeviceDescr_Type(DisplayString):
    """Custom type ciscoFlashDeviceDescr based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CiscoFlashDeviceDescr_Type.__name__ = "DisplayString"
_CiscoFlashDeviceDescr_Object = MibTableColumn
ciscoFlashDeviceDescr = _CiscoFlashDeviceDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 8),
    _CiscoFlashDeviceDescr_Type()
)
ciscoFlashDeviceDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceDescr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceDescr.setDescription("Description of a Flash device. The description is meant to explain what the Flash device and its purpose is. Current values are: System flash - for the primary Flash used to store full system images. Boot flash - for the secondary Flash used to store bootstrap images. The ciscoFlashDeviceDescr, ciscoFlashDeviceController (if applicable), and ciscoFlashPhyEntIndex objects are expected to collectively give all information about a Flash device. The device description will always be available for a removable device, even when the device has been removed.")


class _CiscoFlashDeviceController_Type(DisplayString):
    """Custom type ciscoFlashDeviceController based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CiscoFlashDeviceController_Type.__name__ = "DisplayString"
_CiscoFlashDeviceController_Object = MibTableColumn
ciscoFlashDeviceController = _CiscoFlashDeviceController_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 9),
    _CiscoFlashDeviceController_Type()
)
ciscoFlashDeviceController.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceController.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceController.setDescription("Flash device controller. The h/w card that actually controls Flash read/write/erase. Relevant for the AGS+ systems where Flash may be controlled by the MC+, STR or the ENVM cards, cards that may not actually contain the Flash chips. For systems that have removable PCMCIA flash cards that are controlled by a PCMCIA controller chip, this object may contain a description of that controller chip. Where irrelevant (Flash is a direct memory mapped device accessed directly by the main processor), this object will have an empty (NULL) string.")
_CiscoFlashDeviceCard_Type = InstancePointer
_CiscoFlashDeviceCard_Object = MibTableColumn
ciscoFlashDeviceCard = _CiscoFlashDeviceCard_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 10),
    _CiscoFlashDeviceCard_Type()
)
ciscoFlashDeviceCard.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceCard.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoFlashDeviceCard.setDescription("This object will point to an instance of a card entry in the cardTable. The card entry will give details about the card on which the Flash device is actually located. For most systems, this is usually the main processor board. On the AGS+ systems, Flash is located on a separate multibus card such as the MC. This object will therefore be used to essentially index into cardTable to retrieve details about the card such as cardDescr, cardSlotNumber, etc.")


class _CiscoFlashDeviceProgrammingJumper_Type(Integer32):
    """Custom type ciscoFlashDeviceProgrammingJumper based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("installed", 1),
          ("notInstalled", 2),
          ("unknown", 3))
    )


_CiscoFlashDeviceProgrammingJumper_Type.__name__ = "Integer32"
_CiscoFlashDeviceProgrammingJumper_Object = MibTableColumn
ciscoFlashDeviceProgrammingJumper = _CiscoFlashDeviceProgrammingJumper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 11),
    _CiscoFlashDeviceProgrammingJumper_Type()
)
ciscoFlashDeviceProgrammingJumper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceProgrammingJumper.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceProgrammingJumper.setDescription("This object gives the state of a jumper (if present and can be determined) that controls the programming voltage called Vpp to the Flash device. Vpp is required for programming (erasing and writing) Flash. For certain older technology chips it is also required for identifying the chips (which in turn is required to identify which programming algorithms to use; different chips require different algorithms and commands). The purpose of the jumper, on systems where it is available, is to write protect a Flash device. On most of the newer remote access routers, this jumper is unavailable since users are not expected to visit remote sites just to install and remove the jumpers when upgrading software in the Flash device. The unknown(3) value will be returned for such systems and can be interpreted to mean that a programming jumper is not present or not required on those systems. On systems where the programming jumper state can be read back via a hardware register, the installed(1) or notInstalled(2) value will be returned. This object is expected to be used in conjunction with the ciscoFlashPartitionStatus object whenever that object has the readOnly(1) value. In such a case, this object will indicate whether the programming jumper is a possible reason for the readOnly state.")
_CiscoFlashDeviceInitTime_Type = TimeStamp
_CiscoFlashDeviceInitTime_Object = MibTableColumn
ciscoFlashDeviceInitTime = _CiscoFlashDeviceInitTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 12),
    _CiscoFlashDeviceInitTime_Type()
)
ciscoFlashDeviceInitTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceInitTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceInitTime.setDescription("System time at which device was initialized. For fixed devices, this will be the system time at boot up. For removable devices, it will be the time at which the device was inserted, which may be boot up time, or a later time (if device was inserted later). If a device (fixed or removable) was repartitioned, it will be the time of repartitioning. The purpose of this object is to help a management station determine if a removable device has been changed. The application should retrieve this object prior to any operation and compare with the previously retrieved value. Note that this time will not be real time but a running time maintained by the system. This running time starts from zero when the system boots up. For a removable device that has been removed, this value will be zero.")
_CiscoFlashDeviceRemovable_Type = TruthValue
_CiscoFlashDeviceRemovable_Object = MibTableColumn
ciscoFlashDeviceRemovable = _CiscoFlashDeviceRemovable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 13),
    _CiscoFlashDeviceRemovable_Type()
)
ciscoFlashDeviceRemovable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceRemovable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceRemovable.setDescription("Whether Flash device is removable. Generally, only PCMCIA Flash cards will be treated as removable. Socketed Flash chips and Flash SIMM modules will not be treated as removable. Simply put, only those Flash devices that can be inserted or removed without opening the hardware casing will be considered removable. Further, removable Flash devices are expected to have the necessary hardware support - 1. on-line removal and insertion 2. interrupt generation on removal or insertion.")
_CiscoFlashPhyEntIndex_Type = PhysicalIndex
_CiscoFlashPhyEntIndex_Object = MibTableColumn
ciscoFlashPhyEntIndex = _CiscoFlashPhyEntIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 14),
    _CiscoFlashPhyEntIndex_Type()
)
ciscoFlashPhyEntIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPhyEntIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPhyEntIndex.setDescription("This object indicates the physical entity index of a physical entity in entPhysicalTable which the flash device actually located.")


class _CiscoFlashDeviceNameExtended_Type(DisplayString):
    """Custom type ciscoFlashDeviceNameExtended based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CiscoFlashDeviceNameExtended_Type.__name__ = "DisplayString"
_CiscoFlashDeviceNameExtended_Object = MibTableColumn
ciscoFlashDeviceNameExtended = _CiscoFlashDeviceNameExtended_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 15),
    _CiscoFlashDeviceNameExtended_Type()
)
ciscoFlashDeviceNameExtended.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceNameExtended.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceNameExtended.setDescription("Extended Flash device name whose size can be upto 255 characters. This name is used to refer to the device within the system. Flash operations get directed to a device based on this name. The system has a concept of a default device. This would be the primary or most used device in case of multiple devices. The system directs an operation to the default device whenever a device name is not specified. The device name is therefore mandatory except when the operation is being done on the default device, or, the system supports only a single Flash device. The device name will always be available for a removable device, even when the device has been removed.")
_CiscoFlashDeviceSizeExtended_Type = CounterBasedGauge64
_CiscoFlashDeviceSizeExtended_Object = MibTableColumn
ciscoFlashDeviceSizeExtended = _CiscoFlashDeviceSizeExtended_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 16),
    _CiscoFlashDeviceSizeExtended_Type()
)
ciscoFlashDeviceSizeExtended.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceSizeExtended.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceSizeExtended.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoFlashDeviceSizeExtended.setDescription("Total size of the Flash device. For a removable device, the size will be zero if the device has been removed. This object is a 64-bit version of ciscoFlashDeviceSize.")
_CiscoFlashDeviceMinPartitionSizeExtended_Type = CounterBasedGauge64
_CiscoFlashDeviceMinPartitionSizeExtended_Object = MibTableColumn
ciscoFlashDeviceMinPartitionSizeExtended = _CiscoFlashDeviceMinPartitionSizeExtended_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 2, 1, 17),
    _CiscoFlashDeviceMinPartitionSizeExtended_Type()
)
ciscoFlashDeviceMinPartitionSizeExtended.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashDeviceMinPartitionSizeExtended.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceMinPartitionSizeExtended.setDescription("This object provides the minimum partition size supported for this device. This object is a 64-bit version of ciscoFlashDeviceMinPatitionSize.")
_CiscoFlashChips_ObjectIdentity = ObjectIdentity
ciscoFlashChips = _CiscoFlashChips_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 3)
)
_CiscoFlashChipTable_Object = MibTable
ciscoFlashChipTable = _CiscoFlashChipTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ciscoFlashChipTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashChipTable.setDescription("Table of Flash device chip properties for each initialized Flash device. This table is meant primarily for aiding error diagnosis.")
_CiscoFlashChipEntry_Object = MibTableRow
ciscoFlashChipEntry = _CiscoFlashChipEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 3, 1, 1)
)
ciscoFlashChipEntry.setIndexNames(
    (0, "CISCO-FLASH-MIB", "ciscoFlashDeviceIndex"),
    (0, "CISCO-FLASH-MIB", "ciscoFlashChipIndex"),
)
if mibBuilder.loadTexts:
    ciscoFlashChipEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashChipEntry.setDescription("An entry in the table of chip info for each flash device initialized in the system. An entry is indexed by two objects - the device index and the chip index within that device.")


class _CiscoFlashChipIndex_Type(Integer32):
    """Custom type ciscoFlashChipIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_CiscoFlashChipIndex_Type.__name__ = "Integer32"
_CiscoFlashChipIndex_Object = MibTableColumn
ciscoFlashChipIndex = _CiscoFlashChipIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 3, 1, 1, 1),
    _CiscoFlashChipIndex_Type()
)
ciscoFlashChipIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoFlashChipIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashChipIndex.setDescription("Chip sequence number within selected flash device. Used to index within chip info table. Value starts from 1 and should not be greater than ciscoFlashDeviceChipCount for that device. When retrieving chip information for chips within a partition, the sequence number should lie between ciscoFlashPartitionStartChip & ciscoFlashPartitionEndChip (both inclusive).")


class _CiscoFlashChipCode_Type(DisplayString):
    """Custom type ciscoFlashChipCode based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 5),
    )


_CiscoFlashChipCode_Type.__name__ = "DisplayString"
_CiscoFlashChipCode_Object = MibTableColumn
ciscoFlashChipCode = _CiscoFlashChipCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 3, 1, 1, 2),
    _CiscoFlashChipCode_Type()
)
ciscoFlashChipCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashChipCode.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashChipCode.setDescription("Manufacturer and device code for a chip. Lower byte will contain the device code. Upper byte will contain the manufacturer code. If a chip code is unknown because it could not be queried out of the chip, the value of this object will be 00:00. Since programming algorithms differ from chip type to chip type, this chip code should be used to determine which algorithms to use (and thereby whether the chip is supported in the first place).")


class _CiscoFlashChipDescr_Type(DisplayString):
    """Custom type ciscoFlashChipDescr based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CiscoFlashChipDescr_Type.__name__ = "DisplayString"
_CiscoFlashChipDescr_Object = MibTableColumn
ciscoFlashChipDescr = _CiscoFlashChipDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 3, 1, 1, 3),
    _CiscoFlashChipDescr_Type()
)
ciscoFlashChipDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashChipDescr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashChipDescr.setDescription("Flash chip name corresponding to the chip code. The name will contain the manufacturer and the chip type. It will be of the form : Intel 27F008SA. In the case where a chip code is unknown, this object will be an empty (NULL) string. In the case where the chip code is known but the chip is not supported by the system, this object will be an empty (NULL) string. A management station is therefore expected to use the chip code and the chip description in conjunction to provide additional information whenever the ciscoFlashPartitionStatus object has the readOnly(1) value.")
_CiscoFlashChipWriteRetries_Type = Counter32
_CiscoFlashChipWriteRetries_Object = MibTableColumn
ciscoFlashChipWriteRetries = _CiscoFlashChipWriteRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 3, 1, 1, 4),
    _CiscoFlashChipWriteRetries_Type()
)
ciscoFlashChipWriteRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashChipWriteRetries.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashChipWriteRetries.setDescription("This object will provide a cumulative count (since last system boot up or initialization) of the number of write retries that were done in the chip. If no writes have been done to Flash, the count will be zero. Typically, a maximum of 25 retries are done on a single location before flagging a write error. A management station is expected to get this object for each chip in a partition after a write failure in that partition. To keep a track of retries for a given write operation, the management station would have to retrieve the values for the concerned chips before and after any write operation.")
_CiscoFlashChipEraseRetries_Type = Counter32
_CiscoFlashChipEraseRetries_Object = MibTableColumn
ciscoFlashChipEraseRetries = _CiscoFlashChipEraseRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 3, 1, 1, 5),
    _CiscoFlashChipEraseRetries_Type()
)
ciscoFlashChipEraseRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashChipEraseRetries.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashChipEraseRetries.setDescription("This object will provide a cumulative count (since last system boot up or initialization) of the number of erase retries that were done in the chip. Typically, a maximum of 2000 retries are done in a single erase zone (which may be a full chip or a portion, depending on the chip technology) before flagging an erase error. A management station is expected to get this object for each chip in a partition after an erase failure in that partition. To keep a track of retries for a given erase operation, the management station would have to retrieve the values for the concerned chips before and after any erase operation. Note that erase may be done through an independent command, or through a copy-to-flash command.")
_CiscoFlashChipMaxWriteRetries_Type = Unsigned32
_CiscoFlashChipMaxWriteRetries_Object = MibTableColumn
ciscoFlashChipMaxWriteRetries = _CiscoFlashChipMaxWriteRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 3, 1, 1, 6),
    _CiscoFlashChipMaxWriteRetries_Type()
)
ciscoFlashChipMaxWriteRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashChipMaxWriteRetries.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashChipMaxWriteRetries.setDescription("The maximum number of write retries done at any single location before declaring a write failure.")
_CiscoFlashChipMaxEraseRetries_Type = Unsigned32
_CiscoFlashChipMaxEraseRetries_Object = MibTableColumn
ciscoFlashChipMaxEraseRetries = _CiscoFlashChipMaxEraseRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 3, 1, 1, 7),
    _CiscoFlashChipMaxEraseRetries_Type()
)
ciscoFlashChipMaxEraseRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashChipMaxEraseRetries.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashChipMaxEraseRetries.setDescription("The maximum number of erase retries done within an erase sector before declaring an erase failure.")
_CiscoFlashPartitions_ObjectIdentity = ObjectIdentity
ciscoFlashPartitions = _CiscoFlashPartitions_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4)
)
_CiscoFlashPartitionTable_Object = MibTable
ciscoFlashPartitionTable = _CiscoFlashPartitionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ciscoFlashPartitionTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionTable.setDescription("Table of flash device partition properties for each initialized flash partition. Whenever there is no explicit partitioning done, a single partition spanning the entire device will be assumed to exist. There will therefore always be atleast one partition on a device.")
_CiscoFlashPartitionEntry_Object = MibTableRow
ciscoFlashPartitionEntry = _CiscoFlashPartitionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1)
)
ciscoFlashPartitionEntry.setIndexNames(
    (0, "CISCO-FLASH-MIB", "ciscoFlashDeviceIndex"),
    (0, "CISCO-FLASH-MIB", "ciscoFlashPartitionIndex"),
)
if mibBuilder.loadTexts:
    ciscoFlashPartitionEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionEntry.setDescription("An entry in the table of flash partition properties for each initialized flash partition. Each entry will be indexed by a device number and a partition number within the device.")


class _CiscoFlashPartitionIndex_Type(Unsigned32):
    """Custom type ciscoFlashPartitionIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CiscoFlashPartitionIndex_Type.__name__ = "Unsigned32"
_CiscoFlashPartitionIndex_Object = MibTableColumn
ciscoFlashPartitionIndex = _CiscoFlashPartitionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 1),
    _CiscoFlashPartitionIndex_Type()
)
ciscoFlashPartitionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoFlashPartitionIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionIndex.setDescription("Flash partition sequence number used to index within table of initialized flash partitions.")


class _CiscoFlashPartitionStartChip_Type(Integer32):
    """Custom type ciscoFlashPartitionStartChip based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_CiscoFlashPartitionStartChip_Type.__name__ = "Integer32"
_CiscoFlashPartitionStartChip_Object = MibTableColumn
ciscoFlashPartitionStartChip = _CiscoFlashPartitionStartChip_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 2),
    _CiscoFlashPartitionStartChip_Type()
)
ciscoFlashPartitionStartChip.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionStartChip.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionStartChip.setDescription("Chip sequence number of first chip in partition. Used as an index into the chip table.")


class _CiscoFlashPartitionEndChip_Type(Integer32):
    """Custom type ciscoFlashPartitionEndChip based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_CiscoFlashPartitionEndChip_Type.__name__ = "Integer32"
_CiscoFlashPartitionEndChip_Object = MibTableColumn
ciscoFlashPartitionEndChip = _CiscoFlashPartitionEndChip_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 3),
    _CiscoFlashPartitionEndChip_Type()
)
ciscoFlashPartitionEndChip.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionEndChip.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionEndChip.setDescription("Chip sequence number of last chip in partition. Used as an index into the chip table.")


class _CiscoFlashPartitionSize_Type(Unsigned32):
    """Custom type ciscoFlashPartitionSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CiscoFlashPartitionSize_Type.__name__ = "Unsigned32"
_CiscoFlashPartitionSize_Object = MibTableColumn
ciscoFlashPartitionSize = _CiscoFlashPartitionSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 4),
    _CiscoFlashPartitionSize_Type()
)
ciscoFlashPartitionSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionSize.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionSize.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoFlashPartitionSize.setDescription("Flash partition size. It should be an integral multiple of ciscoFlashDeviceMinPartitionSize. If there is a single partition, this size will be equal to ciscoFlashDeviceSize. If the size of the flash partition is greater than the maximum value reportable by this object then this object should report its maximum value(4,294,967,295) and ciscoFlashPartitionSizeExtended must be used to report the flash partition's size.")
_CiscoFlashPartitionFreeSpace_Type = Gauge32
_CiscoFlashPartitionFreeSpace_Object = MibTableColumn
ciscoFlashPartitionFreeSpace = _CiscoFlashPartitionFreeSpace_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 5),
    _CiscoFlashPartitionFreeSpace_Type()
)
ciscoFlashPartitionFreeSpace.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionFreeSpace.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionFreeSpace.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoFlashPartitionFreeSpace.setDescription("Free space within a Flash partition. Note that the actual size of a file in Flash includes a small overhead that represents the file system's file header. Certain file systems may also have a partition or device header overhead to be considered when computing the free space. Free space will be computed as total partition size less size of all existing files (valid/invalid/deleted files and including file header of each file), less size of any partition header, less size of header of next file to be copied in. In short, this object will give the size of the largest file that can be copied in. The management entity will not be expected to know or use any overheads such as file and partition header lengths, since such overheads may vary from file system to file system. Deleted files in Flash do not free up space. A partition may have to be erased in order to reclaim the space occupied by files. If the free space within a flash partition is greater than the maximum value reportable by this object then this object should report its maximum value(4,294,967,295) and ciscoFlashPartitionFreeSpaceExtended must be used to report the flash partition's free space.")
_CiscoFlashPartitionFileCount_Type = Gauge32
_CiscoFlashPartitionFileCount_Object = MibTableColumn
ciscoFlashPartitionFileCount = _CiscoFlashPartitionFileCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 6),
    _CiscoFlashPartitionFileCount_Type()
)
ciscoFlashPartitionFileCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionFileCount.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionFileCount.setDescription("Count of all files in a flash partition. Both good and bad (deleted or invalid checksum) files will be included in this count.")


class _CiscoFlashPartitionChecksumAlgorithm_Type(Integer32):
    """Custom type ciscoFlashPartitionChecksumAlgorithm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("simpleChecksum", 1),
          ("undefined", 2),
          ("simpleCRC", 3))
    )


_CiscoFlashPartitionChecksumAlgorithm_Type.__name__ = "Integer32"
_CiscoFlashPartitionChecksumAlgorithm_Object = MibTableColumn
ciscoFlashPartitionChecksumAlgorithm = _CiscoFlashPartitionChecksumAlgorithm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 7),
    _CiscoFlashPartitionChecksumAlgorithm_Type()
)
ciscoFlashPartitionChecksumAlgorithm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionChecksumAlgorithm.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionChecksumAlgorithm.setDescription("Checksum algorithm identifier for checksum method used by the file system. Normally, this would be fixed for a particular file system. When a file system writes a file to Flash, it checksums the data written. The checksum then serves as a way to validate the data read back whenever the file is opened for reading. Since there is no way, when using TFTP, to guarantee that a network download has been error free (since UDP checksums may not have been enabled), this object together with the ciscoFlashFileChecksum object provides a method for any management station to regenerate the checksum of the original file on the server and compare checksums to ensure that the file download to Flash was error free. simpleChecksum represents a simple 1s complement addition of short word values. Other algorithm values will be added as necessary.")


class _CiscoFlashPartitionStatus_Type(Integer32):
    """Custom type ciscoFlashPartitionStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("readOnly", 1),
          ("runFromFlash", 2),
          ("readWrite", 3))
    )


_CiscoFlashPartitionStatus_Type.__name__ = "Integer32"
_CiscoFlashPartitionStatus_Object = MibTableColumn
ciscoFlashPartitionStatus = _CiscoFlashPartitionStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 8),
    _CiscoFlashPartitionStatus_Type()
)
ciscoFlashPartitionStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionStatus.setDescription("Flash partition status can be : * readOnly if device is not programmable either because chips could not be recognized or an erroneous mismatch of chips was detected. Chip recognition may fail either because the chips are not supported by the system, or because the Vpp voltage required to identify chips has been disabled via the programming jumper. The ciscoFlashDeviceProgrammingJumper, ciscoFlashChipCode, and ciscoFlashChipDescr objects can be examined to get more details on the cause of this status * runFromFlash (RFF) if current image is running from this partition. The ciscoFlashPartitionUpgradeMethod object will then indicate whether the Flash Load Helper can be used to write a file to this partition or not. * readWrite if partition is programmable.")


class _CiscoFlashPartitionUpgradeMethod_Type(Integer32):
    """Custom type ciscoFlashPartitionUpgradeMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("rxbootFLH", 2),
          ("direct", 3))
    )


_CiscoFlashPartitionUpgradeMethod_Type.__name__ = "Integer32"
_CiscoFlashPartitionUpgradeMethod_Object = MibTableColumn
ciscoFlashPartitionUpgradeMethod = _CiscoFlashPartitionUpgradeMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 9),
    _CiscoFlashPartitionUpgradeMethod_Type()
)
ciscoFlashPartitionUpgradeMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionUpgradeMethod.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionUpgradeMethod.setDescription("Flash partition upgrade method, ie., method by which new files can be downloaded into the partition. FLH stands for Flash Load Helper, a feature provided on run-from-Flash systems for upgrading Flash. This feature uses the bootstrap code in ROMs to help in automatic download. This object should be retrieved if the partition status is runFromFlash(2). If the partition status is readOnly(1), the upgrade method would depend on the reason for the readOnly status. For eg., it may simply be a matter of installing the programming jumper, or it may require execution of a later version of software that supports the Flash chips. unknown - the current system image does not know how Flash can be programmed. A possible method would be to reload the ROM image and perform the upgrade manually. rxbootFLH - the Flash Load Helper is available to download files to Flash. A copy-to-flash command can be used and this system image will automatically reload the Rxboot image in ROM and direct it to carry out the download request. direct - will be done directly by this image.")


class _CiscoFlashPartitionName_Type(DisplayString):
    """Custom type ciscoFlashPartitionName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CiscoFlashPartitionName_Type.__name__ = "DisplayString"
_CiscoFlashPartitionName_Object = MibTableColumn
ciscoFlashPartitionName = _CiscoFlashPartitionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 10),
    _CiscoFlashPartitionName_Type()
)
ciscoFlashPartitionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionName.setDescription("Flash partition name used to refer to a partition by the system. This can be any alpha-numeric character string of the form AAAAAAAAnn, where A represents an optional alpha character and n a numeric character. Any numeric characters must always form the trailing part of the string. The system will strip off the alpha characters and use the numeric portion to map to a partition index. Flash operations get directed to a device partition based on this name. The system has a concept of a default partition. This would be the first partition in the device. The system directs an operation to the default partition whenever a partition name is not specified. The partition name is therefore mandatory except when the operation is being done on the default partition, or the device has just one partition (is not partitioned).")
_CiscoFlashPartitionNeedErasure_Type = TruthValue
_CiscoFlashPartitionNeedErasure_Object = MibTableColumn
ciscoFlashPartitionNeedErasure = _CiscoFlashPartitionNeedErasure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 11),
    _CiscoFlashPartitionNeedErasure_Type()
)
ciscoFlashPartitionNeedErasure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionNeedErasure.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionNeedErasure.setDescription("This object indicates whether a partition requires erasure before any write operations can be done in it. A management station should therefore retrieve this object prior to attempting any write operation. A partition requires erasure after it becomes full free space left is less than or equal to the (filesystem file header size). A partition also requires erasure if the system does not find the existence of any file system when it boots up. The partition may be erased explicitly through the erase(5) command, or by using the copyToFlashWithErase(1) command. If a copyToFlashWithoutErase(2) command is issued when this object has the TRUE value, the command will fail.")


class _CiscoFlashPartitionFileNameLength_Type(Integer32):
    """Custom type ciscoFlashPartitionFileNameLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_CiscoFlashPartitionFileNameLength_Type.__name__ = "Integer32"
_CiscoFlashPartitionFileNameLength_Object = MibTableColumn
ciscoFlashPartitionFileNameLength = _CiscoFlashPartitionFileNameLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 12),
    _CiscoFlashPartitionFileNameLength_Type()
)
ciscoFlashPartitionFileNameLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionFileNameLength.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionFileNameLength.setDescription("Maximum file name length supported by the file system. Max file name length will depend on the file system implemented. Today, all file systems support a max length of at least 48 bytes. A management entity must use this object when prompting a user for, or deriving the Flash file name length.")
_CiscoFlashPartitionSizeExtended_Type = CounterBasedGauge64
_CiscoFlashPartitionSizeExtended_Object = MibTableColumn
ciscoFlashPartitionSizeExtended = _CiscoFlashPartitionSizeExtended_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 13),
    _CiscoFlashPartitionSizeExtended_Type()
)
ciscoFlashPartitionSizeExtended.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionSizeExtended.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionSizeExtended.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoFlashPartitionSizeExtended.setDescription("Flash partition size. It should be an integral multiple of ciscoFlashDeviceMinPartitionSize. If there is a single partition, this size will be equal to ciscoFlashDeviceSize. This object is a 64-bit version of ciscoFlashPartitionSize")
_CiscoFlashPartitionFreeSpaceExtended_Type = CounterBasedGauge64
_CiscoFlashPartitionFreeSpaceExtended_Object = MibTableColumn
ciscoFlashPartitionFreeSpaceExtended = _CiscoFlashPartitionFreeSpaceExtended_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 14),
    _CiscoFlashPartitionFreeSpaceExtended_Type()
)
ciscoFlashPartitionFreeSpaceExtended.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitionFreeSpaceExtended.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionFreeSpaceExtended.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoFlashPartitionFreeSpaceExtended.setDescription("Free space within a Flash partition. Note that the actual size of a file in Flash includes a small overhead that represents the file system's file header. Certain file systems may also have a partition or device header overhead to be considered when computing the free space. Free space will be computed as total partition size less size of all existing files (valid/invalid/deleted files and including file header of each file), less size of any partition header, less size of header of next file to be copied in. In short, this object will give the size of the largest file that can be copied in. The management entity will not be expected to know or use any overheads such as file and partition header lengths, since such overheads may vary from file system to file system. Deleted files in Flash do not free up space. A partition may have to be erased in order to reclaim the space occupied by files. This object is a 64-bit version of ciscoFlashPartitionFreeSpace")
_CiscoFlashPartitionLowSpaceNotifThreshold_Type = Percent
_CiscoFlashPartitionLowSpaceNotifThreshold_Object = MibTableColumn
ciscoFlashPartitionLowSpaceNotifThreshold = _CiscoFlashPartitionLowSpaceNotifThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 1, 1, 15),
    _CiscoFlashPartitionLowSpaceNotifThreshold_Type()
)
ciscoFlashPartitionLowSpaceNotifThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoFlashPartitionLowSpaceNotifThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionLowSpaceNotifThreshold.setDescription("This object specifies the minimum threshold value in percentage of free space for each partition. If the free space available goes below this threshold value and if ciscoFlashPartionLowSpaceNotifEnable is set to true, ciscoFlashPartitionLowSpaceNotif will be generated. When the available free space comes back to the threshold value ciscoFlashPartionLowSpaceRecoveryNotif will be generated.")
_CiscoFlashFiles_ObjectIdentity = ObjectIdentity
ciscoFlashFiles = _CiscoFlashFiles_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2)
)
_CiscoFlashFileTable_Object = MibTable
ciscoFlashFileTable = _CiscoFlashFileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 1)
)
if mibBuilder.loadTexts:
    ciscoFlashFileTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileTable.setDescription("Table of information for files in a Flash partition.")
_CiscoFlashFileEntry_Object = MibTableRow
ciscoFlashFileEntry = _CiscoFlashFileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 1, 1)
)
ciscoFlashFileEntry.setIndexNames(
    (0, "CISCO-FLASH-MIB", "ciscoFlashDeviceIndex"),
    (0, "CISCO-FLASH-MIB", "ciscoFlashPartitionIndex"),
    (0, "CISCO-FLASH-MIB", "ciscoFlashFileIndex"),
)
if mibBuilder.loadTexts:
    ciscoFlashFileEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileEntry.setDescription("An entry in the table of Flash file properties for each initialized Flash partition. Each entry represents a file and gives details about the file. An entry is indexed using the device number, partition number within the device, and file number within the partition.")


class _CiscoFlashFileIndex_Type(Unsigned32):
    """Custom type ciscoFlashFileIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CiscoFlashFileIndex_Type.__name__ = "Unsigned32"
_CiscoFlashFileIndex_Object = MibTableColumn
ciscoFlashFileIndex = _CiscoFlashFileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 1, 1, 1),
    _CiscoFlashFileIndex_Type()
)
ciscoFlashFileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoFlashFileIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileIndex.setDescription("Flash file sequence number used to index within a Flash partition directory table.")
_CiscoFlashFileSize_Type = Unsigned32
_CiscoFlashFileSize_Object = MibTableColumn
ciscoFlashFileSize = _CiscoFlashFileSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 1, 1, 2),
    _CiscoFlashFileSize_Type()
)
ciscoFlashFileSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashFileSize.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileSize.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoFlashFileSize.setDescription("Size of the file in bytes. Note that this size does not include the size of the filesystem file header. File size will always be non-zero.")
_CiscoFlashFileChecksum_Type = ChecksumString
_CiscoFlashFileChecksum_Object = MibTableColumn
ciscoFlashFileChecksum = _CiscoFlashFileChecksum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 1, 1, 3),
    _CiscoFlashFileChecksum_Type()
)
ciscoFlashFileChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashFileChecksum.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileChecksum.setDescription("File checksum stored in the file header. This checksum is computed and stored when the file is written into Flash. It serves to validate the data written into Flash. Whereas the system will generate and store the checksum internally in hexadecimal form, this object will provide the checksum in a string form. The checksum will be available for all valid and invalid-checksum files.")


class _CiscoFlashFileStatus_Type(Integer32):
    """Custom type ciscoFlashFileStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("deleted", 1),
          ("invalidChecksum", 2),
          ("valid", 3))
    )


_CiscoFlashFileStatus_Type.__name__ = "Integer32"
_CiscoFlashFileStatus_Object = MibTableColumn
ciscoFlashFileStatus = _CiscoFlashFileStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 1, 1, 4),
    _CiscoFlashFileStatus_Type()
)
ciscoFlashFileStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashFileStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileStatus.setDescription("Status of a file. A file could be explicitly deleted if the file system supports such a user command facility. Alternately, an existing good file would be automatically deleted if another good file with the same name were copied in. Note that deleted files continue to occupy prime Flash real estate. A file is marked as having an invalid checksum if any checksum mismatch was detected while writing or reading the file. Incomplete files (files truncated either because of lack of free space, or a network download failure) are also written with a bad checksum and marked as invalid.")


class _CiscoFlashFileName_Type(DisplayString):
    """Custom type ciscoFlashFileName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CiscoFlashFileName_Type.__name__ = "DisplayString"
_CiscoFlashFileName_Object = MibTableColumn
ciscoFlashFileName = _CiscoFlashFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 1, 1, 5),
    _CiscoFlashFileName_Type()
)
ciscoFlashFileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashFileName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileName.setDescription("Flash file name as specified by the user copying in the file. The name should not include the colon (:) character as it is a special separator character used to delineate the device name, partition name, and the file name.")
_CiscoFlashFileType_Type = FlashFileType
_CiscoFlashFileType_Object = MibTableColumn
ciscoFlashFileType = _CiscoFlashFileType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 1, 1, 6),
    _CiscoFlashFileType_Type()
)
ciscoFlashFileType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashFileType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileType.setDescription("Type of the file.")
_CiscoFlashFileDate_Type = DateAndTime
_CiscoFlashFileDate_Object = MibTableColumn
ciscoFlashFileDate = _CiscoFlashFileDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 1, 1, 7),
    _CiscoFlashFileDate_Type()
)
ciscoFlashFileDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashFileDate.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileDate.setDescription("The time at which this file was created.")
_CiscoFlashFileByTypeTable_Object = MibTable
ciscoFlashFileByTypeTable = _CiscoFlashFileByTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 2)
)
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeTable.setDescription("Table of information for files on the manageable flash devices sorted by File Types.")
_CiscoFlashFileByTypeEntry_Object = MibTableRow
ciscoFlashFileByTypeEntry = _CiscoFlashFileByTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 2, 1)
)
ciscoFlashFileByTypeEntry.setIndexNames(
    (0, "CISCO-FLASH-MIB", "ciscoFlashFileType"),
    (0, "CISCO-FLASH-MIB", "ciscoFlashDeviceIndex"),
    (0, "CISCO-FLASH-MIB", "ciscoFlashPartitionIndex"),
    (0, "CISCO-FLASH-MIB", "ciscoFlashFileIndex"),
)
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeEntry.setDescription("An entry in the table of Flash file properties for each initialized Flash partition. Each entry represents a file sorted by file type. This table contains exactly the same set of rows as are contained in the ciscoFlashFileTable but in a different order, i.e., ordered by the type of file, given by ciscoFlashFileType; the device number, given by ciscoFlashDeviceIndex; the partition number within the device, given by ciscoFlashPartitionIndex; the file number within the partition, given by ciscoFlashFileIndex.")
_CiscoFlashFileByTypeSize_Type = Unsigned32
_CiscoFlashFileByTypeSize_Object = MibTableColumn
ciscoFlashFileByTypeSize = _CiscoFlashFileByTypeSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 2, 1, 1),
    _CiscoFlashFileByTypeSize_Type()
)
ciscoFlashFileByTypeSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeSize.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeSize.setUnits("bytes")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeSize.setDescription("This object represents exactly the same info as ciscoFlashFileSize object in ciscoFlashFileTable.")
_CiscoFlashFileByTypeChecksum_Type = ChecksumString
_CiscoFlashFileByTypeChecksum_Object = MibTableColumn
ciscoFlashFileByTypeChecksum = _CiscoFlashFileByTypeChecksum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 2, 1, 2),
    _CiscoFlashFileByTypeChecksum_Type()
)
ciscoFlashFileByTypeChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeChecksum.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeChecksum.setDescription("This object represents exactly the same info as ciscoFlashFileChecksum object in ciscoFlashFileTable.")


class _CiscoFlashFileByTypeStatus_Type(Integer32):
    """Custom type ciscoFlashFileByTypeStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("deleted", 1),
          ("invalidChecksum", 2),
          ("valid", 3))
    )


_CiscoFlashFileByTypeStatus_Type.__name__ = "Integer32"
_CiscoFlashFileByTypeStatus_Object = MibTableColumn
ciscoFlashFileByTypeStatus = _CiscoFlashFileByTypeStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 2, 1, 3),
    _CiscoFlashFileByTypeStatus_Type()
)
ciscoFlashFileByTypeStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeStatus.setDescription("This object represents exactly the same info as ciscoFlashFileStatus object in ciscoFlashFileTable.")


class _CiscoFlashFileByTypeName_Type(DisplayString):
    """Custom type ciscoFlashFileByTypeName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CiscoFlashFileByTypeName_Type.__name__ = "DisplayString"
_CiscoFlashFileByTypeName_Object = MibTableColumn
ciscoFlashFileByTypeName = _CiscoFlashFileByTypeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 2, 1, 4),
    _CiscoFlashFileByTypeName_Type()
)
ciscoFlashFileByTypeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeName.setDescription("This object represents exactly the same info as ciscoFlashFileName object in ciscoFlashFileTable.")
_CiscoFlashFileByTypeDate_Type = DateAndTime
_CiscoFlashFileByTypeDate_Object = MibTableColumn
ciscoFlashFileByTypeDate = _CiscoFlashFileByTypeDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 1, 4, 2, 2, 1, 5),
    _CiscoFlashFileByTypeDate_Type()
)
ciscoFlashFileByTypeDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeDate.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileByTypeDate.setDescription("This object represents exactly the same info as ciscoFlashFileDate object in ciscoFlashFileTable.")
_CiscoFlashOps_ObjectIdentity = ObjectIdentity
ciscoFlashOps = _CiscoFlashOps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2)
)
_CiscoFlashCopyTable_Object = MibTable
ciscoFlashCopyTable = _CiscoFlashCopyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ciscoFlashCopyTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyTable.setDescription("A table of Flash copy operation entries. Each entry represents a Flash copy operation (to or from Flash) that has been initiated.")
_CiscoFlashCopyEntry_Object = MibTableRow
ciscoFlashCopyEntry = _CiscoFlashCopyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1)
)
ciscoFlashCopyEntry.setIndexNames(
    (0, "CISCO-FLASH-MIB", "ciscoFlashCopySerialNumber"),
)
if mibBuilder.loadTexts:
    ciscoFlashCopyEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyEntry.setDescription("A Flash copy operation entry. Each entry consists of a command, a source, and optional parameters such as protocol to be used, a destination, a server address, etc. A management station wishing to create an entry should first generate a pseudo-random serial number to be used as the index to this sparse table. The station should then create the associated instance of the row status object. It must also, either in the same or in successive PDUs, create the associated instance of the command and parameter objects. It should also modify the default values for any of the parameter objects if the defaults are not appropriate. Once the appropriate instances of all the command objects have been created, either by an explicit SNMP set request or by default, the row status should be set to active to initiate the operation. Note that this entire procedure may be initiated via a single set request which specifies a row status of createAndGo as well as specifies valid values for the non-defaulted parameter objects. Once an operation has been activated, it cannot be stopped. Once the operation completes, the management station should retrieve the value of the status object (and time if desired), and delete the entry. In order to prevent old entries from clogging the table, entries will be aged out, but an entry will never be deleted within 5 minutes of completing.")


class _CiscoFlashCopySerialNumber_Type(Integer32):
    """Custom type ciscoFlashCopySerialNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoFlashCopySerialNumber_Type.__name__ = "Integer32"
_CiscoFlashCopySerialNumber_Object = MibTableColumn
ciscoFlashCopySerialNumber = _CiscoFlashCopySerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 1),
    _CiscoFlashCopySerialNumber_Type()
)
ciscoFlashCopySerialNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoFlashCopySerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopySerialNumber.setDescription("Object which specifies a unique entry in the table. A management station wishing to initiate a copy operation should use a pseudo-random value for this object when creating or modifying an instance of a ciscoFlashCopyEntry.")


class _CiscoFlashCopyCommand_Type(Integer32):
    """Custom type ciscoFlashCopyCommand based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("copyToFlashWithErase", 1),
          ("copyToFlashWithoutErase", 2),
          ("copyFromFlash", 3),
          ("copyFromFlhLog", 4))
    )


_CiscoFlashCopyCommand_Type.__name__ = "Integer32"
_CiscoFlashCopyCommand_Object = MibTableColumn
ciscoFlashCopyCommand = _CiscoFlashCopyCommand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 2),
    _CiscoFlashCopyCommand_Type()
)
ciscoFlashCopyCommand.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashCopyCommand.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyCommand.setDescription("The copy command to be executed. Mandatory. Note that it is possible for a system to support multiple file systems (different file systems on different Flash devices, or different file systems on different partitions within a device). Each such file system may support only a subset of these commands. If a command is unsupported, the invalidOperation(3) error will be reported in the operation status. Command Remarks copyToFlashWithErase Copy a file to flash; erase flash before copy. Use the TFTP or rcp protocol. copyToFlashWithoutErase Copy a file to flash; do not erase. Note that this command will fail if the PartitionNeedErasure object specifies that the partition being copied to needs erasure. Use the TFTP or rcp protocol. copyFromFlash Copy a file from flash using the TFTP, rcp or lex protocol. Note that the lex protocol can only be used to copy to a lex device. copyFromFlhLog Copy contents of FLH log to server using TFTP protocol. Command table Parameters copyToFlashWithErase CopyProtocol CopyServerAddress CopySourceName CopyDestinationName (opt) CopyRemoteUserName (opt) CopyNotifyOnCompletion (opt) copyToFlashWithoutErase CopyProtocol CopyServerAddress CopySourceName CopyDestinationName (opt) CopyRemoteUserName (opt) CopyNotifyOnCompletion (opt) copyFromFlash CopyProtocol CopyServerAddress CopySourceName CopyDestinationName (opt) CopyRemoteUserName (opt) CopyNotifyOnCompletion (opt) copyFromFlhLog CopyProtocol CopyServerAddress CopyDestinationName CopyNotifyOnCompletion (opt)")


class _CiscoFlashCopyProtocol_Type(Integer32):
    """Custom type ciscoFlashCopyProtocol based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("tftp", 1),
          ("rcp", 2),
          ("lex", 3),
          ("ftp", 4),
          ("scp", 5),
          ("sftp", 6))
    )


_CiscoFlashCopyProtocol_Type.__name__ = "Integer32"
_CiscoFlashCopyProtocol_Object = MibTableColumn
ciscoFlashCopyProtocol = _CiscoFlashCopyProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 3),
    _CiscoFlashCopyProtocol_Type()
)
ciscoFlashCopyProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashCopyProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyProtocol.setDescription("The protocol to be used for any copy. Optional. Will default to tftp if not specified. Since feature support depends on a software release, version number within the release, platform, and maybe the image type (subset type), a management station would be expected to somehow determine the protocol support for a command.")


class _CiscoFlashCopyServerAddress_Type(IpAddress):
    """Custom type ciscoFlashCopyServerAddress based on IpAddress"""
    defaultHexValue = "FFFFFFFF"


_CiscoFlashCopyServerAddress_Type.__name__ = "IpAddress"
_CiscoFlashCopyServerAddress_Object = MibTableColumn
ciscoFlashCopyServerAddress = _CiscoFlashCopyServerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 4),
    _CiscoFlashCopyServerAddress_Type()
)
ciscoFlashCopyServerAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashCopyServerAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoFlashCopyServerAddress.setDescription("The server address to be used for any copy. Optional. Will default to 'FFFFFFFF'H (or 255.255.255.255). Since this object can just hold only IPv4 Transport type, it is deprecated and replaced by ciscoFlashCopyServerAddrRev1.")


class _CiscoFlashCopySourceName_Type(DisplayString):
    """Custom type ciscoFlashCopySourceName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CiscoFlashCopySourceName_Type.__name__ = "DisplayString"
_CiscoFlashCopySourceName_Object = MibTableColumn
ciscoFlashCopySourceName = _CiscoFlashCopySourceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 5),
    _CiscoFlashCopySourceName_Type()
)
ciscoFlashCopySourceName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashCopySourceName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopySourceName.setDescription("Source file name, either in Flash or on a server, depending on the type of copy command. Mandatory. For a copy from Flash: File name must be of the form [device>:][:] where is a value obtained from FlashDeviceName, is obtained from FlashPartitionName and is the name of a file in Flash. A management station could derive its own partition name as per the description for the ciscoFlashPartitionName object. If <device> is not specified, the default Flash device will be assumed. If <partition> is not specified, the default partition will be assumed. If a device is not partitioned into 2 or more partitions, this value may be left out. For a copy to Flash, the file name will be as per the file naming conventions and path to the file on the server.")


class _CiscoFlashCopyDestinationName_Type(DisplayString):
    """Custom type ciscoFlashCopyDestinationName based on DisplayString"""
    defaultHexValue = ""

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CiscoFlashCopyDestinationName_Type.__name__ = "DisplayString"
_CiscoFlashCopyDestinationName_Object = MibTableColumn
ciscoFlashCopyDestinationName = _CiscoFlashCopyDestinationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 6),
    _CiscoFlashCopyDestinationName_Type()
)
ciscoFlashCopyDestinationName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashCopyDestinationName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyDestinationName.setDescription("Destination file name. For a copy to Flash: File name must be of the form {device>:][<partition>:]<file> where <device> is a value obtained from FlashDeviceName, <partition> is obtained from FlashPartitionName and <file> is any character string that does not have embedded colon characters. A management station could derive its own partition name as per the description for the ciscoFlashPartitionName object. If <device> is not specified, the default Flash device will be assumed. If <partition> is not specified, the default partition will be assumed. If a device is not partitioned into 2 or more partitions, this value may be left out. If <file> is not specified, it will default to <file> specified in ciscoFlashCopySourceName. For a copy from Flash via tftp or rcp, the file name will be as per the file naming conventions and destination sub-directory on the server. If not specified, <file> from the source file name will be used. For a copy from Flash via lex, this string will consist of numeric characters specifying the interface on the lex box that will receive the source flash image.")


class _CiscoFlashCopyRemoteUserName_Type(DisplayString):
    """Custom type ciscoFlashCopyRemoteUserName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CiscoFlashCopyRemoteUserName_Type.__name__ = "DisplayString"
_CiscoFlashCopyRemoteUserName_Object = MibTableColumn
ciscoFlashCopyRemoteUserName = _CiscoFlashCopyRemoteUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 7),
    _CiscoFlashCopyRemoteUserName_Type()
)
ciscoFlashCopyRemoteUserName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashCopyRemoteUserName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyRemoteUserName.setDescription("Remote user name for copy via rcp protocol. Optional. This object will be ignored for protocols other than rcp. If specified, it will override the remote user-name configured through the rcmd remote-username configuration command. The remote user-name is sent as the server user-name in an rcp command request sent by the system to a remote rcp server.")


class _CiscoFlashCopyStatus_Type(Integer32):
    """Custom type ciscoFlashCopyStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19)
        )
    )
    namedValues = NamedValues(
        *(("copyOperationPending", 0),
          ("copyInProgress", 1),
          ("copyOperationSuccess", 2),
          ("copyInvalidOperation", 3),
          ("copyInvalidProtocol", 4),
          ("copyInvalidSourceName", 5),
          ("copyInvalidDestName", 6),
          ("copyInvalidServerAddress", 7),
          ("copyDeviceBusy", 8),
          ("copyDeviceOpenError", 9),
          ("copyDeviceError", 10),
          ("copyDeviceNotProgrammable", 11),
          ("copyDeviceFull", 12),
          ("copyFileOpenError", 13),
          ("copyFileTransferError", 14),
          ("copyFileChecksumError", 15),
          ("copyNoMemory", 16),
          ("copyUnknownFailure", 17),
          ("copyInvalidSignature", 18),
          ("copyProhibited", 19))
    )


_CiscoFlashCopyStatus_Type.__name__ = "Integer32"
_CiscoFlashCopyStatus_Object = MibTableColumn
ciscoFlashCopyStatus = _CiscoFlashCopyStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 8),
    _CiscoFlashCopyStatus_Type()
)
ciscoFlashCopyStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashCopyStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyStatus.setDescription("The status of the specified copy operation. copyOperationPending : operation request is received and pending for validation and process copyInProgress : specified operation is active copyOperationSuccess : specified operation is supported and completed successfully copyInvalidOperation : command invalid or command-protocol-device combination unsupported copyInvalidProtocol : invalid protocol specified copyInvalidSourceName : invalid source file name specified For the copy from flash to lex operation, this error code will be returned when the source file is not a valid lex image. copyInvalidDestName : invalid target name (file or partition or device name) specified For the copy from flash to lex operation, this error code will be returned when no lex devices are connected to the router or when an invalid lex interface number has been specified in the destination string. copyInvalidServerAddress : invalid server address specified copyDeviceBusy : specified device is in use and locked by another process copyDeviceOpenError : invalid device name copyDeviceError : device read, write or erase error copyDeviceNotProgrammable : device is read-only but a write or erase operation was specified copyDeviceFull : device is filled to capacity copyFileOpenError : invalid file name; file not found in partition copyFileTransferError : file transfer was unsuccessfull; network failure copyFileChecksumError : file checksum in Flash failed copyNoMemory : system running low on memory copyUnknownFailure : failure unknown copyProhibited: stop user from overwriting current boot image file.")


class _CiscoFlashCopyNotifyOnCompletion_Type(TruthValue):
    """Custom type ciscoFlashCopyNotifyOnCompletion based on TruthValue"""
    defaultValue = 2


_CiscoFlashCopyNotifyOnCompletion_Type.__name__ = "TruthValue"
_CiscoFlashCopyNotifyOnCompletion_Object = MibTableColumn
ciscoFlashCopyNotifyOnCompletion = _CiscoFlashCopyNotifyOnCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 9),
    _CiscoFlashCopyNotifyOnCompletion_Type()
)
ciscoFlashCopyNotifyOnCompletion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashCopyNotifyOnCompletion.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyNotifyOnCompletion.setDescription("Specifies whether or not a notification should be generated on the completion of the copy operation. If specified, ciscoFlashCopyCompletionTrap will be generated. It is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the notification to be delivered.")
_CiscoFlashCopyTime_Type = TimeTicks
_CiscoFlashCopyTime_Object = MibTableColumn
ciscoFlashCopyTime = _CiscoFlashCopyTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 10),
    _CiscoFlashCopyTime_Type()
)
ciscoFlashCopyTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashCopyTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyTime.setDescription("Time taken for the copy operation. This object will be like a stopwatch, starting when the operation starts, stopping when the operation completes. If a management entity keeps a database of completion times for various operations, it can then use the stopwatch capability to display percentage completion time.")
_CiscoFlashCopyEntryStatus_Type = RowStatus
_CiscoFlashCopyEntryStatus_Object = MibTableColumn
ciscoFlashCopyEntryStatus = _CiscoFlashCopyEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 11),
    _CiscoFlashCopyEntryStatus_Type()
)
ciscoFlashCopyEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashCopyEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyEntryStatus.setDescription("The status of this table entry.")


class _CiscoFlashCopyVerify_Type(TruthValue):
    """Custom type ciscoFlashCopyVerify based on TruthValue"""
    defaultValue = 2


_CiscoFlashCopyVerify_Type.__name__ = "TruthValue"
_CiscoFlashCopyVerify_Object = MibTableColumn
ciscoFlashCopyVerify = _CiscoFlashCopyVerify_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 12),
    _CiscoFlashCopyVerify_Type()
)
ciscoFlashCopyVerify.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashCopyVerify.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyVerify.setDescription("Specifies whether the file that is copied need to be verified for integrity / authenticity, after copy succeeds. If it is set to true, and if the file that is copied doesn't have integrity /authenticity attachement, or the integrity / authenticity check fails, then the command will be aborted, and the file that is copied will be deleted from the destination file system.")


class _CiscoFlashCopyServerAddrType_Type(InetAddressType):
    """Custom type ciscoFlashCopyServerAddrType based on InetAddressType"""
    defaultValue = 1


_CiscoFlashCopyServerAddrType_Type.__name__ = "InetAddressType"
_CiscoFlashCopyServerAddrType_Object = MibTableColumn
ciscoFlashCopyServerAddrType = _CiscoFlashCopyServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 13),
    _CiscoFlashCopyServerAddrType_Type()
)
ciscoFlashCopyServerAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashCopyServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyServerAddrType.setDescription("This object indicates the transport type of the address contained in ciscoFlashCopyServerAddrRev1. Optional. Will default to '1' (IPv4 address type).")


class _CiscoFlashCopyServerAddrRev1_Type(InetAddress):
    """Custom type ciscoFlashCopyServerAddrRev1 based on InetAddress"""
    defaultHexValue = "FFFFFFFF"


_CiscoFlashCopyServerAddrRev1_Type.__name__ = "InetAddress"
_CiscoFlashCopyServerAddrRev1_Object = MibTableColumn
ciscoFlashCopyServerAddrRev1 = _CiscoFlashCopyServerAddrRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 14),
    _CiscoFlashCopyServerAddrRev1_Type()
)
ciscoFlashCopyServerAddrRev1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashCopyServerAddrRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyServerAddrRev1.setDescription("The server address to be used for any copy. Optional. Will default to 'FFFFFFFF'H (or 255.255.255.255). The Format of this address depends on the value of the ciscoFlashCopyServerAddrType. This object deprecates the old ciscoFlashCopyServerAddress object.")


class _CiscoFlashCopyRemotePassword_Type(DisplayString):
    """Custom type ciscoFlashCopyRemotePassword based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 40),
    )


_CiscoFlashCopyRemotePassword_Type.__name__ = "DisplayString"
_CiscoFlashCopyRemotePassword_Object = MibTableColumn
ciscoFlashCopyRemotePassword = _CiscoFlashCopyRemotePassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 1, 1, 15),
    _CiscoFlashCopyRemotePassword_Type()
)
ciscoFlashCopyRemotePassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashCopyRemotePassword.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyRemotePassword.setDescription("Password used by ftp, sftp or scp for copying a file to/from an ftp/sftp/scp server. This object must be created when the ciscoFlashCopyProtocol is ftp, sftp or scp. Reading it returns a zero-length string for security reasons.")
_CiscoFlashPartitioningTable_Object = MibTable
ciscoFlashPartitioningTable = _CiscoFlashPartitioningTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ciscoFlashPartitioningTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningTable.setDescription("A table of Flash partitioning operation entries. Each entry represents a Flash partitioning operation that has been initiated.")
_CiscoFlashPartitioningEntry_Object = MibTableRow
ciscoFlashPartitioningEntry = _CiscoFlashPartitioningEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 2, 1)
)
ciscoFlashPartitioningEntry.setIndexNames(
    (0, "CISCO-FLASH-MIB", "ciscoFlashPartitioningSerialNumber"),
)
if mibBuilder.loadTexts:
    ciscoFlashPartitioningEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningEntry.setDescription("A Flash partitioning operation entry. Each entry consists of the command, the target device, the partition count, and optionally the partition sizes. A management station wishing to create an entry should first generate a pseudo-random serial number to be used as the index to this sparse table. The station should then create the associated instance of the row status object. It must also, either in the same or in successive PDUs, create the associated instance of the command and parameter objects. It should also modify the default values for any of the parameter objects if the defaults are not appropriate. Once the appropriate instances of all the command objects have been created, either by an explicit SNMP set request or by default, the row status should be set to active to initiate the operation. Note that this entire procedure may be initiated via a single set request which specifies a row status of createAndGo as well as specifies valid values for the non-defaulted parameter objects. Once an operation has been activated, it cannot be stopped. Once the operation completes, the management station should retrieve the value of the status object (and time if desired), and delete the entry. In order to prevent old entries from clogging the table, entries will be aged out, but an entry will never be deleted within 5 minutes of completing.")


class _CiscoFlashPartitioningSerialNumber_Type(Integer32):
    """Custom type ciscoFlashPartitioningSerialNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoFlashPartitioningSerialNumber_Type.__name__ = "Integer32"
_CiscoFlashPartitioningSerialNumber_Object = MibTableColumn
ciscoFlashPartitioningSerialNumber = _CiscoFlashPartitioningSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 2, 1, 1),
    _CiscoFlashPartitioningSerialNumber_Type()
)
ciscoFlashPartitioningSerialNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningSerialNumber.setDescription("Object which specifies a unique entry in the partitioning operations table. A management station wishing to initiate a partitioning operation should use a pseudo-random value for this object when creating or modifying an instance of a ciscoFlashPartitioningEntry.")


class _CiscoFlashPartitioningCommand_Type(Integer32):
    """Custom type ciscoFlashPartitioningCommand based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            1
        )
    )
    namedValues = NamedValues(
        ("partition", 1)
    )


_CiscoFlashPartitioningCommand_Type.__name__ = "Integer32"
_CiscoFlashPartitioningCommand_Object = MibTableColumn
ciscoFlashPartitioningCommand = _CiscoFlashPartitioningCommand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 2, 1, 2),
    _CiscoFlashPartitioningCommand_Type()
)
ciscoFlashPartitioningCommand.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningCommand.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningCommand.setDescription("The partitioning command to be executed. Mandatory. If the command is unsupported, the partitioningInvalidOperation error will be reported in the operation status. Command Remarks partition Partition a Flash device. All the prerequisites for partitioning must be met for this command to succeed. Command table Parameters 1) partition PartitioningDestinationName PartitioningPartitionCount PartitioningPartitionSizes (opt) PartitioningNotifyOnCompletion (opt)")


class _CiscoFlashPartitioningDestinationName_Type(DisplayString):
    """Custom type ciscoFlashPartitioningDestinationName based on DisplayString"""
    defaultHexValue = ""

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CiscoFlashPartitioningDestinationName_Type.__name__ = "DisplayString"
_CiscoFlashPartitioningDestinationName_Object = MibTableColumn
ciscoFlashPartitioningDestinationName = _CiscoFlashPartitioningDestinationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 2, 1, 3),
    _CiscoFlashPartitioningDestinationName_Type()
)
ciscoFlashPartitioningDestinationName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningDestinationName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningDestinationName.setDescription("Destination device name. This name will be the value obtained from FlashDeviceName. If the name is not specified, the default Flash device will be assumed.")


class _CiscoFlashPartitioningPartitionCount_Type(Unsigned32):
    """Custom type ciscoFlashPartitioningPartitionCount based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CiscoFlashPartitioningPartitionCount_Type.__name__ = "Unsigned32"
_CiscoFlashPartitioningPartitionCount_Object = MibTableColumn
ciscoFlashPartitioningPartitionCount = _CiscoFlashPartitioningPartitionCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 2, 1, 4),
    _CiscoFlashPartitioningPartitionCount_Type()
)
ciscoFlashPartitioningPartitionCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningPartitionCount.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningPartitionCount.setDescription("This object is used to specify the number of partitions to be created. Its value cannot exceed the value of ciscoFlashDeviceMaxPartitions. To undo partitioning (revert to a single partition), this object must have the value 1.")


class _CiscoFlashPartitioningPartitionSizes_Type(DisplayString):
    """Custom type ciscoFlashPartitioningPartitionSizes based on DisplayString"""
    defaultHexValue = ""


_CiscoFlashPartitioningPartitionSizes_Type.__name__ = "DisplayString"
_CiscoFlashPartitioningPartitionSizes_Object = MibTableColumn
ciscoFlashPartitioningPartitionSizes = _CiscoFlashPartitioningPartitionSizes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 2, 1, 5),
    _CiscoFlashPartitioningPartitionSizes_Type()
)
ciscoFlashPartitioningPartitionSizes.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningPartitionSizes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningPartitionSizes.setDescription("This object is used to explicitly specify the size of each partition to be created. The size of each partition will be in units of ciscoFlashDeviceMinPartitionSize. The value of this object will be in the form: <part1>:<part2>...:<partn> If partition sizes are not specified, the system will calculate default sizes based on the partition count, the minimum partition size, and the device size. Partition size need not be specified when undoing partitioning (partition count is 1). If partition sizes are specified, the number of sizes specified must exactly match the partition count. If not, the partitioning command will be rejected with the invalidPartitionSizes error .")


class _CiscoFlashPartitioningStatus_Type(Integer32):
    """Custom type ciscoFlashPartitioningStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11)
        )
    )
    namedValues = NamedValues(
        *(("partitioningInProgress", 1),
          ("partitioningOperationSuccess", 2),
          ("partitioningInvalidOperation", 3),
          ("partitioningInvalidDestName", 4),
          ("partitioningInvalidPartitionCount", 5),
          ("partitioningInvalidPartitionSizes", 6),
          ("partitioningDeviceBusy", 7),
          ("partitioningDeviceOpenError", 8),
          ("partitioningDeviceError", 9),
          ("partitioningNoMemory", 10),
          ("partitioningUnknownFailure", 11))
    )


_CiscoFlashPartitioningStatus_Type.__name__ = "Integer32"
_CiscoFlashPartitioningStatus_Object = MibTableColumn
ciscoFlashPartitioningStatus = _CiscoFlashPartitioningStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 2, 1, 6),
    _CiscoFlashPartitioningStatus_Type()
)
ciscoFlashPartitioningStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningStatus.setDescription("The status of the specified partitioning operation. partitioningInProgress : specified operation is active partitioningOperationSuccess : specified operation is supported and completed successfully partitioningInvalidOperation : command invalid or command-protocol-device combination unsupported partitioningInvalidDestName : invalid target name (file or partition or device name) specified partitioningInvalidPartitionCount : invalid partition count specified for the partitioning command partitioningInvalidPartitionSizes : invalid partition size, or invalid count of partition sizes partitioningDeviceBusy : specified device is in use and locked by another process partitioningDeviceOpenError : invalid device name partitioningDeviceError : device read, write or erase error partitioningNoMemory : system running low on memory partitioningUnknownFailure : failure unknown")


class _CiscoFlashPartitioningNotifyOnCompletion_Type(TruthValue):
    """Custom type ciscoFlashPartitioningNotifyOnCompletion based on TruthValue"""
    defaultValue = 2


_CiscoFlashPartitioningNotifyOnCompletion_Type.__name__ = "TruthValue"
_CiscoFlashPartitioningNotifyOnCompletion_Object = MibTableColumn
ciscoFlashPartitioningNotifyOnCompletion = _CiscoFlashPartitioningNotifyOnCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 2, 1, 7),
    _CiscoFlashPartitioningNotifyOnCompletion_Type()
)
ciscoFlashPartitioningNotifyOnCompletion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningNotifyOnCompletion.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningNotifyOnCompletion.setDescription("Specifies whether or not a notification should be generated on the completion of the partitioning operation. If specified, ciscoFlashPartitioningCompletionTrap will be generated. It is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the notification to be delivered.")
_CiscoFlashPartitioningTime_Type = TimeTicks
_CiscoFlashPartitioningTime_Object = MibTableColumn
ciscoFlashPartitioningTime = _CiscoFlashPartitioningTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 2, 1, 8),
    _CiscoFlashPartitioningTime_Type()
)
ciscoFlashPartitioningTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningTime.setDescription("Time taken for the operation. This object will be like a stopwatch, starting when the operation starts, stopping when the operation completes. If a management entity keeps a database of completion times for various operations, it can then use the stopwatch capability to display percentage completion time.")
_CiscoFlashPartitioningEntryStatus_Type = RowStatus
_CiscoFlashPartitioningEntryStatus_Object = MibTableColumn
ciscoFlashPartitioningEntryStatus = _CiscoFlashPartitioningEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 2, 1, 9),
    _CiscoFlashPartitioningEntryStatus_Type()
)
ciscoFlashPartitioningEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningEntryStatus.setDescription("The status of this table entry.")
_CiscoFlashMiscOpTable_Object = MibTable
ciscoFlashMiscOpTable = _CiscoFlashMiscOpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 3)
)
if mibBuilder.loadTexts:
    ciscoFlashMiscOpTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpTable.setDescription("A table of misc Flash operation entries. Each entry represents a Flash operation that has been initiated.")
_CiscoFlashMiscOpEntry_Object = MibTableRow
ciscoFlashMiscOpEntry = _CiscoFlashMiscOpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 3, 1)
)
ciscoFlashMiscOpEntry.setIndexNames(
    (0, "CISCO-FLASH-MIB", "ciscoFlashMiscOpSerialNumber"),
)
if mibBuilder.loadTexts:
    ciscoFlashMiscOpEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpEntry.setDescription("A Flash operation entry. Each entry consists of a command, a target, and any optional parameters. A management station wishing to create an entry should first generate a pseudo-random serial number to be used as the index to this sparse table. The station should then create the associated instance of the row status object. It must also, either in the same or in successive PDUs, create the associated instance of the command and parameter objects. It should also modify the default values for any of the parameter objects if the defaults are not appropriate. Once the appropriate instances of all the command objects have been created, either by an explicit SNMP set request or by default, the row status should be set to active to initiate the operation. Note that this entire procedure may be initiated via a single set request which specifies a row status of createAndGo as well as specifies valid values for the non-defaulted parameter objects. Once an operation has been activated, it cannot be stopped. Once the operation completes, the management station should retrieve the value of the status object (and time if desired), and delete the entry. In order to prevent old entries from clogging the table, entries will be aged out, but an entry will never be deleted within 5 minutes of completing.")


class _CiscoFlashMiscOpSerialNumber_Type(Integer32):
    """Custom type ciscoFlashMiscOpSerialNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoFlashMiscOpSerialNumber_Type.__name__ = "Integer32"
_CiscoFlashMiscOpSerialNumber_Object = MibTableColumn
ciscoFlashMiscOpSerialNumber = _CiscoFlashMiscOpSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 3, 1, 1),
    _CiscoFlashMiscOpSerialNumber_Type()
)
ciscoFlashMiscOpSerialNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpSerialNumber.setDescription("Object which specifies a unique entry in the table. A management station wishing to initiate a flash operation should use a pseudo-random value for this object when creating or modifying an instance of a ciscoFlashMiscOpEntry.")


class _CiscoFlashMiscOpCommand_Type(Integer32):
    """Custom type ciscoFlashMiscOpCommand based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("erase", 1),
          ("verify", 2),
          ("delete", 3),
          ("undelete", 4),
          ("squeeze", 5),
          ("format", 6))
    )


_CiscoFlashMiscOpCommand_Type.__name__ = "Integer32"
_CiscoFlashMiscOpCommand_Object = MibTableColumn
ciscoFlashMiscOpCommand = _CiscoFlashMiscOpCommand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 3, 1, 2),
    _CiscoFlashMiscOpCommand_Type()
)
ciscoFlashMiscOpCommand.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpCommand.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpCommand.setDescription("The command to be executed. Mandatory. Note that it is possible for a system to support multiple file systems (different file systems on different Flash devices, or different file systems on different partitions within a device). Each such file system may support only a subset of these commands. If a command is unsupported, the miscOpInvalidOperation(3) error will be reported in the operation status. Command Remarks erase Erase flash. verify Verify flash file checksum. delete Delete a file. undelete Revive a deleted file . Note that there are limits on the number of times a file can be deleted and undeleted. When this limit is exceeded, the system will return the appropriate error. squeeze Recover space occupied by deleted files. This command preserves the good files, erases out the file system, then restores the preserved good files. format Format a flash device. Command table Parameters erase MiscOpDestinationName MiscOpNotifyOnCompletion (opt) verify MiscOpDestinationName MiscOpNotifyOnCompletion (opt) delete MiscOpDestinationName MiscOpNotifyOnCompletion (opt) undelete MiscOpDestinationName MiscOpNotifyOnCompletion (opt) squeeze MiscOpDestinationName MiscOpNotifyOnCompletion (opt) format MiscOpDestinationName MiscOpNotifyOnCompletion (opt)")


class _CiscoFlashMiscOpDestinationName_Type(DisplayString):
    """Custom type ciscoFlashMiscOpDestinationName based on DisplayString"""
    defaultHexValue = ""

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CiscoFlashMiscOpDestinationName_Type.__name__ = "DisplayString"
_CiscoFlashMiscOpDestinationName_Object = MibTableColumn
ciscoFlashMiscOpDestinationName = _CiscoFlashMiscOpDestinationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 3, 1, 3),
    _CiscoFlashMiscOpDestinationName_Type()
)
ciscoFlashMiscOpDestinationName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpDestinationName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpDestinationName.setDescription("Destination file, or partition name. File name must be of the form [device>:][<partition>:]<file> where <device> is a value obtained from FlashDeviceName, <partition> is obtained from FlashPartitionName and <file> is the name of a file in Flash. While leading and/or trailing whitespaces are acceptable, no whitespaces are allowed within the path itself. A management station could derive its own partition name as per the description for the ciscoFlashPartitionName object. If <device> is not specified, the default Flash device will be assumed. If <partition> is not specified, the default partition will be assumed. If a device is not partitioned into 2 or more partitions, this value may be left out. For an operation on a partition, eg., the erase command, this object would specify the partition name in the form: [device>:][<partition>:]")


class _CiscoFlashMiscOpStatus_Type(Integer32):
    """Custom type ciscoFlashMiscOpStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              18,
              19,
              20)
        )
    )
    namedValues = NamedValues(
        *(("miscOpInProgress", 1),
          ("miscOpOperationSuccess", 2),
          ("miscOpInvalidOperation", 3),
          ("miscOpInvalidDestName", 4),
          ("miscOpDeviceBusy", 5),
          ("miscOpDeviceOpenError", 6),
          ("miscOpDeviceError", 7),
          ("miscOpDeviceNotProgrammable", 8),
          ("miscOpFileOpenError", 9),
          ("miscOpFileDeleteFailure", 10),
          ("miscOpFileUndeleteFailure", 11),
          ("miscOpFileChecksumError", 12),
          ("miscOpNoMemory", 13),
          ("miscOpUnknownFailure", 14),
          ("miscOpSqueezeFailure", 18),
          ("miscOpNoSuchFile", 19),
          ("miscOpFormatFailure", 20))
    )


_CiscoFlashMiscOpStatus_Type.__name__ = "Integer32"
_CiscoFlashMiscOpStatus_Object = MibTableColumn
ciscoFlashMiscOpStatus = _CiscoFlashMiscOpStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 3, 1, 4),
    _CiscoFlashMiscOpStatus_Type()
)
ciscoFlashMiscOpStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpStatus.setDescription("The status of the specified operation. miscOpInProgress : specified operation is active miscOpOperationSuccess : specified operation is supported and completed successfully miscOpInvalidOperation : command invalid or command-protocol-device combination unsupported miscOpInvalidDestName : invalid target name (file or partition or device name) specified miscOpDeviceBusy : specified device is in use and locked by another process miscOpDeviceOpenError : invalid device name miscOpDeviceError : device read, write or erase error miscOpDeviceNotProgrammable : device is read-only but a write or erase operation was specified miscOpFileOpenError : invalid file name; file not found in partition miscOpFileDeleteFailure : file could not be deleted; delete count exceeded miscOpFileUndeleteFailure : file could not be undeleted; undelete count exceeded miscOpFileChecksumError : file has a bad checksum miscOpNoMemory : system running low on memory miscOpUnknownFailure : failure unknown miscOpSqueezeFailure : the squeeze operation failed miscOpNoSuchFile : a valid but nonexistent file name was specified miscOpFormatFailure : the format operation failed")


class _CiscoFlashMiscOpNotifyOnCompletion_Type(TruthValue):
    """Custom type ciscoFlashMiscOpNotifyOnCompletion based on TruthValue"""
    defaultValue = 2


_CiscoFlashMiscOpNotifyOnCompletion_Type.__name__ = "TruthValue"
_CiscoFlashMiscOpNotifyOnCompletion_Object = MibTableColumn
ciscoFlashMiscOpNotifyOnCompletion = _CiscoFlashMiscOpNotifyOnCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 3, 1, 5),
    _CiscoFlashMiscOpNotifyOnCompletion_Type()
)
ciscoFlashMiscOpNotifyOnCompletion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpNotifyOnCompletion.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpNotifyOnCompletion.setDescription("Specifies whether or not a notification should be generated on the completion of an operation. If specified, ciscoFlashMiscOpCompletionTrap will be generated. It is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the notification to be delivered.")
_CiscoFlashMiscOpTime_Type = TimeTicks
_CiscoFlashMiscOpTime_Object = MibTableColumn
ciscoFlashMiscOpTime = _CiscoFlashMiscOpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 3, 1, 6),
    _CiscoFlashMiscOpTime_Type()
)
ciscoFlashMiscOpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpTime.setDescription("Time taken for the operation. This object will be like a stopwatch, starting when the operation starts, stopping when the operation completes. If a management entity keeps a database of completion times for various operations, it can then use the stopwatch capability to display percentage completion time.")
_CiscoFlashMiscOpEntryStatus_Type = RowStatus
_CiscoFlashMiscOpEntryStatus_Object = MibTableColumn
ciscoFlashMiscOpEntryStatus = _CiscoFlashMiscOpEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 2, 3, 1, 7),
    _CiscoFlashMiscOpEntryStatus_Type()
)
ciscoFlashMiscOpEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpEntryStatus.setDescription("The status of this table entry.")
_CiscoFlashMIBTrapPrefix_ObjectIdentity = ObjectIdentity
ciscoFlashMIBTrapPrefix = _CiscoFlashMIBTrapPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3)
)
_CiscoFlashMIBTraps_ObjectIdentity = ObjectIdentity
ciscoFlashMIBTraps = _CiscoFlashMIBTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0)
)
_CiscoFlashCfg_ObjectIdentity = ObjectIdentity
ciscoFlashCfg = _CiscoFlashCfg_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 4)
)


class _CiscoFlashCfgDevInsNotifEnable_Type(TruthValue):
    """Custom type ciscoFlashCfgDevInsNotifEnable based on TruthValue"""
    defaultValue = 2


_CiscoFlashCfgDevInsNotifEnable_Type.__name__ = "TruthValue"
_CiscoFlashCfgDevInsNotifEnable_Object = MibScalar
ciscoFlashCfgDevInsNotifEnable = _CiscoFlashCfgDevInsNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 4, 1),
    _CiscoFlashCfgDevInsNotifEnable_Type()
)
ciscoFlashCfgDevInsNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoFlashCfgDevInsNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCfgDevInsNotifEnable.setDescription("Specifies whether or not a notification should be generated on the insertion of a Flash device. If the value of this object is 'true' then the ciscoFlashDeviceInsertedNotif notification will be generated. If the value of this object is 'false' then the ciscoFlashDeviceInsertedNotif notification will not be generated. It is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the notification to be delivered.")


class _CiscoFlashCfgDevRemNotifEnable_Type(TruthValue):
    """Custom type ciscoFlashCfgDevRemNotifEnable based on TruthValue"""
    defaultValue = 2


_CiscoFlashCfgDevRemNotifEnable_Type.__name__ = "TruthValue"
_CiscoFlashCfgDevRemNotifEnable_Object = MibScalar
ciscoFlashCfgDevRemNotifEnable = _CiscoFlashCfgDevRemNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 4, 2),
    _CiscoFlashCfgDevRemNotifEnable_Type()
)
ciscoFlashCfgDevRemNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoFlashCfgDevRemNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCfgDevRemNotifEnable.setDescription("Specifies whether or not a notification should be generated on the removal of a Flash device. If the value of this object is 'true' then the ciscoFlashDeviceRemovedNotif notification will be generated. If the value of this object is 'false' then the ciscoFlashDeviceRemovedNotif notification will not be generated. It is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the notification to be delivered.")
_CiscoFlashPartitionLowSpaceNotifEnable_Type = TruthValue
_CiscoFlashPartitionLowSpaceNotifEnable_Object = MibScalar
ciscoFlashPartitionLowSpaceNotifEnable = _CiscoFlashPartitionLowSpaceNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 4, 3),
    _CiscoFlashPartitionLowSpaceNotifEnable_Type()
)
ciscoFlashPartitionLowSpaceNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoFlashPartitionLowSpaceNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionLowSpaceNotifEnable.setDescription("This object specifies whether or not a notification should be generated when the free space falls below the threshold value on a flash partition and on recovery from low space. If the value of this object is 'true' then ciscoFlashPartitionLowSpaceNotif and ciscoFlashPartitionLowSpaceRecoveryNotif notifications will be generated. If the value of this object is 'false' then the ciscoFlashPartitionLowSpaceNotif and ciscoFlashPartitionLowSpaceRecoveryNotif notifications will not be generated. It is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the notifications to be delivered.")
_CiscoFlashMIBConformance_ObjectIdentity = ObjectIdentity
ciscoFlashMIBConformance = _CiscoFlashMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2)
)
_CiscoFlashMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoFlashMIBCompliances = _CiscoFlashMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1)
)
_CiscoFlashMIBGroups_ObjectIdentity = ObjectIdentity
ciscoFlashMIBGroups = _CiscoFlashMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2)
)

# Managed Objects groups

ciscoFlashDeviceInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 1)
)
ciscoFlashDeviceInfoGroup.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDevicesSupported"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceName"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceDescr"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceProgrammingJumper"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInitTime"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceChipCount"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceRemovable"))
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoFlashDeviceInfoGroup.setDescription("A collection of objects providing mandatory Flash device level information.")

ciscoFlashDeviceOptionalInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 2)
)
ciscoFlashDeviceOptionalInfoGroup.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceMinPartitionSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceMaxPartitions"),
        ("CISCO-FLASH-MIB", "ciscoFlashDevicePartitions"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceController"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceCard"))
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceOptionalInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoFlashDeviceOptionalInfoGroup.setDescription("A collection of optional objects providing Flash device level information.")

ciscoFlashChipInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 3)
)
ciscoFlashChipInfoGroup.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashChipCode"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipDescr"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipWriteRetries"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipEraseRetries"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipMaxWriteRetries"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipMaxEraseRetries"))
)
if mibBuilder.loadTexts:
    ciscoFlashChipInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashChipInfoGroup.setDescription("A collection of objects providing Flash chip level information.")

ciscoFlashPartitionInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 4)
)
ciscoFlashPartitionInfoGroup.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashPartitionStartChip"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionEndChip"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionFreeSpace"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionFileCount"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionChecksumAlgorithm"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionStatus"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionUpgradeMethod"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionName"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionNeedErasure"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionFileNameLength"))
)
if mibBuilder.loadTexts:
    ciscoFlashPartitionInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoFlashPartitionInfoGroup.setDescription("A collection of objects providing Flash partition level information. Where a Flash device has not been partitioned or does not support partitioning, a partition is synonymous with the entire device.")

ciscoFlashFileInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 5)
)
ciscoFlashFileInfoGroup.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashFileSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileChecksum"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileStatus"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileName"))
)
if mibBuilder.loadTexts:
    ciscoFlashFileInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoFlashFileInfoGroup.setDescription("A collection of objects providing Flash file level information.")

ciscoFlashCopyOpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 6)
)
ciscoFlashCopyOpGroup.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashCopyCommand"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyProtocol"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyServerAddress"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopySourceName"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyDestinationName"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyRemoteUserName"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyStatus"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyNotifyOnCompletion"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyTime"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyEntryStatus"))
)
if mibBuilder.loadTexts:
    ciscoFlashCopyOpGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoFlashCopyOpGroup.setDescription("A collection of objects providing the ability to copy files to and from a Flash partition.")

ciscoFlashPartitioningOpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 7)
)
ciscoFlashPartitioningOpGroup.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashPartitioningCommand"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningDestinationName"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningPartitionCount"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningPartitionSizes"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningStatus"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningNotifyOnCompletion"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningTime"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningEntryStatus"))
)
if mibBuilder.loadTexts:
    ciscoFlashPartitioningOpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitioningOpGroup.setDescription("A collection of objects providing the ability to partition a Flash device.")

ciscoFlashMiscOpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 8)
)
ciscoFlashMiscOpGroup.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashMiscOpCommand"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpDestinationName"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpStatus"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpNotifyOnCompletion"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpTime"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpEntryStatus"))
)
if mibBuilder.loadTexts:
    ciscoFlashMiscOpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashMiscOpGroup.setDescription("A collection of objects providing the ability to perform misc operations (erase, file verification, etc) in a Flash device.")

ciscoFlashFileInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 10)
)
ciscoFlashFileInfoGroupRev1.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashFileSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileChecksum"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileStatus"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileName"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileType"))
)
if mibBuilder.loadTexts:
    ciscoFlashFileInfoGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileInfoGroupRev1.setDescription("A collection of objects providing Flash file level information.")

ciscoFlashDeviceInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 12)
)
ciscoFlashDeviceInfoGroupRev1.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDevicesSupported"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceName"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceDescr"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceProgrammingJumper"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInitTime"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceChipCount"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceRemovable"),
        ("CISCO-FLASH-MIB", "ciscoFlashCfgDevInsNotifEnable"),
        ("CISCO-FLASH-MIB", "ciscoFlashCfgDevRemNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceInfoGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoFlashDeviceInfoGroupRev1.setDescription("A collection of objects providing mandatory Flash device level information.")

ciscoFlashDeviceOptionalInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 13)
)
ciscoFlashDeviceOptionalInfoGroupRev1.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceMinPartitionSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceMaxPartitions"),
        ("CISCO-FLASH-MIB", "ciscoFlashDevicePartitions"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceController"),
        ("CISCO-FLASH-MIB", "ciscoFlashPhyEntIndex"))
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceOptionalInfoGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceOptionalInfoGroupRev1.setDescription("A collection of optional objects providing Flash device level information. This deprecates ciscoFlashDeviceOptionalInfoGroup object group.")

ciscoFlashCopyOpGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 14)
)
ciscoFlashCopyOpGroupRev1.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashCopyCommand"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyProtocol"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyServerAddress"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopySourceName"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyDestinationName"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyRemoteUserName"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyStatus"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyNotifyOnCompletion"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyTime"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyEntryStatus"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyVerify"))
)
if mibBuilder.loadTexts:
    ciscoFlashCopyOpGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoFlashCopyOpGroupRev1.setDescription("A collection of objects providing the ability to copy files to and from a Flash partition. This group is deprecated by new group ciscoFlashCopyOpGroupRev2.")

ciscoFlashDeviceInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 15)
)
ciscoFlashDeviceInfoGroupRev2.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDevicesSupported"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceNameExtended"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceDescr"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceProgrammingJumper"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInitTime"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceChipCount"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceRemovable"),
        ("CISCO-FLASH-MIB", "ciscoFlashCfgDevInsNotifEnable"),
        ("CISCO-FLASH-MIB", "ciscoFlashCfgDevRemNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceInfoGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceInfoGroupRev2.setDescription("A collection of objects providing mandatory Flash device level information.")

ciscoFlashCopyOpGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 16)
)
ciscoFlashCopyOpGroupRev2.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashCopyCommand"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyProtocol"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopySourceName"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyDestinationName"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyRemoteUserName"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyStatus"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyNotifyOnCompletion"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyTime"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyEntryStatus"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyVerify"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyServerAddrType"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyServerAddrRev1"))
)
if mibBuilder.loadTexts:
    ciscoFlashCopyOpGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyOpGroupRev2.setDescription("A collection of objects providing the ability to copy files to and from a Flash partition. This Group deprecates ciscoFlashCopyOpGroupRev1.")

ciscoFlashCopyOpGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 18)
)
ciscoFlashCopyOpGroupRev3.setObjects(
    ("CISCO-FLASH-MIB", "ciscoFlashCopyRemotePassword")
)
if mibBuilder.loadTexts:
    ciscoFlashCopyOpGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashCopyOpGroupRev3.setDescription("A collection of objects providing the ability to copy files to and from a Flash partition. This Group supplements ciscoFlashCopyOpGroupRev2.")

ciscoFlashFileInfoGroupSupp1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 19)
)
ciscoFlashFileInfoGroupSupp1.setObjects(
    ("CISCO-FLASH-MIB", "ciscoFlashFileDate")
)
if mibBuilder.loadTexts:
    ciscoFlashFileInfoGroupSupp1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileInfoGroupSupp1.setDescription("A collection of objects providing Flash file level information in addition to the objects found in ciscoFlashFileInfoGroupRev1.")

ciscoFlashFileTypeInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 20)
)
ciscoFlashFileTypeInfoGroup.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashFileByTypeSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileByTypeChecksum"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileByTypeStatus"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileByTypeName"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileByTypeDate"))
)
if mibBuilder.loadTexts:
    ciscoFlashFileTypeInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashFileTypeInfoGroup.setDescription("A collection of objects providing Flash file information which are sorted by file type.")

ciscoFlashDeviceInfoExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 21)
)
ciscoFlashDeviceInfoExtGroup.setObjects(
    ("CISCO-FLASH-MIB", "ciscoFlashDeviceSizeExtended")
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceInfoExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceInfoExtGroup.setDescription("A collection of objects providing high capacity mandatory Flash device level information.")

ciscoFlashPartitionInfoExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 22)
)
ciscoFlashPartitionInfoExtGroup.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashPartitionSizeExtended"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionFreeSpaceExtended"))
)
if mibBuilder.loadTexts:
    ciscoFlashPartitionInfoExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionInfoExtGroup.setDescription("A collection of objects providing haigh capacity Flash partition level information.")

ciscoFlashDeviceInfoExtGroupSupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 23)
)
ciscoFlashDeviceInfoExtGroupSupRev1.setObjects(
    ("CISCO-FLASH-MIB", "ciscoFlashDeviceMinPartitionSizeExtended")
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceInfoExtGroupSupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashDeviceInfoExtGroupSupRev1.setDescription("A collection of objects providing high capacity mandatory Flash device level information. This Group is supplement to ciscoFlashDeviceInfoExtGroup.")

ciscoFlashPartitionInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 24)
)
ciscoFlashPartitionInfoGroupRev1.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashPartitionStartChip"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionEndChip"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionFreeSpace"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionFileCount"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionChecksumAlgorithm"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionStatus"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionUpgradeMethod"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionName"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionNeedErasure"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionFileNameLength"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionLowSpaceNotifThreshold"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionLowSpaceNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoFlashPartitionInfoGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFlashPartitionInfoGroupRev1.setDescription("A collection of objects providing Flash partition level information. Where a Flash device has not been partitioned or does not support partitioning, a partition is synonymous with the entire device.")


# Notification objects

ciscoFlashCopyCompletionTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 1)
)
ciscoFlashCopyCompletionTrap.setObjects(
    ("CISCO-FLASH-MIB", "ciscoFlashCopyStatus")
)
if mibBuilder.loadTexts:
    ciscoFlashCopyCompletionTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashCopyCompletionTrap.setDescription("A ciscoFlashCopyCompletionTrap is sent at the completion of a flash copy operation if such a trap was requested when the operation was initiated.")

ciscoFlashPartitioningCompletionTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 2)
)
ciscoFlashPartitioningCompletionTrap.setObjects(
    ("CISCO-FLASH-MIB", "ciscoFlashPartitioningStatus")
)
if mibBuilder.loadTexts:
    ciscoFlashPartitioningCompletionTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashPartitioningCompletionTrap.setDescription("A ciscoFlashPartitioningCompletionTrap is sent at the completion of a partitioning operation if such a trap was requested when the operation was initiated.")

ciscoFlashMiscOpCompletionTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 3)
)
ciscoFlashMiscOpCompletionTrap.setObjects(
    ("CISCO-FLASH-MIB", "ciscoFlashMiscOpStatus")
)
if mibBuilder.loadTexts:
    ciscoFlashMiscOpCompletionTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashMiscOpCompletionTrap.setDescription("A ciscoFlashMiscOpCompletionTrap is sent at the completion of a miscellaneous flash operation (enumerated in ciscoFlashMiscOpCommand) if such a trap was requested when the operation was initiated.")

ciscoFlashDeviceChangeTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 4)
)
ciscoFlashDeviceChangeTrap.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceMinPartitionSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceName"))
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceChangeTrap.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashDeviceChangeTrap.setDescription("A ciscoFlashDeviceChangeTrap is sent whenever a removable Flash device is inserted or removed.")

ciscoFlashDeviceInsertedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 5)
)
ciscoFlashDeviceInsertedNotif.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceMinPartitionSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceName"))
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceInsertedNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashDeviceInsertedNotif.setDescription("A ciscoFlashDeviceInsertedNotif notification is sent whenever a removable Flash device is inserted.")

ciscoFlashDeviceRemovedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 6)
)
ciscoFlashDeviceRemovedNotif.setObjects(
    ("CISCO-FLASH-MIB", "ciscoFlashDeviceName")
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceRemovedNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashDeviceRemovedNotif.setDescription("A ciscoFlashDeviceRemovedNotif notification is sent whenever a removable Flash device is removed.")

ciscoFlashDeviceInsertedNotifRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 7)
)
ciscoFlashDeviceInsertedNotifRev1.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceMinPartitionSize"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceNameExtended"))
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceInsertedNotifRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashDeviceInsertedNotifRev1.setDescription("A ciscoFlashDeviceInsertedNotif notification is sent whenever a removable Flash device is inserted ciscoFlashDeviceInsertedNotifRev1 depcrecates ciscoFlashDeviceInsertedNotif since it uses ciscoFlashDeviceName as a varbind which is deprecated")

ciscoFlashDeviceRemovedNotifRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 8)
)
ciscoFlashDeviceRemovedNotifRev1.setObjects(
    ("CISCO-FLASH-MIB", "ciscoFlashDeviceNameExtended")
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceRemovedNotifRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashDeviceRemovedNotifRev1.setDescription("A ciscoFlashDeviceRemovedNotif notification is sent whenever a removable Flash device is removed. ciscoFlashDeviceRemovedNotifRev1 depcrecates ciscoFlashDeviceRemovedNotif since it uses ciscoFlashDeviceName as a varbind which is deprecated")

ciscoFlashPartitionLowSpaceNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 9)
)
ciscoFlashPartitionLowSpaceNotif.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashPartitionName"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionFreeSpaceExtended"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionLowSpaceNotifThreshold"))
)
if mibBuilder.loadTexts:
    ciscoFlashPartitionLowSpaceNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashPartitionLowSpaceNotif.setDescription("A ciscoFlashPartitionLowSpaceNotif notification is sent when the percentage of free space in a flash partition falls below ciscoFlashPartitionLowSpaceNotifThreshold.This notification will be generated when the value of ciscoFlashPartitionLowSpaceNotifEnable is true. ciscoFlashPartitionName indicates the name of the flash partition for which this notification has been sent. ciscoFlashPartitionFreeSpaceExtended indicates the free space available with in the flash partition. ciscoFlashPartitionLowSpaceNotifThreshold indicates the minimum threshold value in percentage of free space for each partition.")

ciscoFlashPartitionLowSpaceRecoveryNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 10)
)
ciscoFlashPartitionLowSpaceRecoveryNotif.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashPartitionName"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionFreeSpaceExtended"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionLowSpaceNotifThreshold"))
)
if mibBuilder.loadTexts:
    ciscoFlashPartitionLowSpaceRecoveryNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashPartitionLowSpaceRecoveryNotif.setDescription("A ciscoFlashPartitionLowSpaceRecoveryNotif notification is sent whenever the free space in a flash partition becomes normal once it has gone low. This notification will be generated when the value of ciscoFlashPartitionLowSpaceNotifEnable is true. This trap is generated as a recovery notification for ciscoFlashPartitionLowSpaceNotif. ciscoFlashPartitionName indicates the name of the flash partition for which this notification has been sent. ciscoFlashPartitionFreeSpaceExtended indicates the free space available with in the flash partition. ciscoFlashPartitionLowSpaceNotifThreshold indicates the minimum threshold value in percentage of free space for each partition.")

ciscoFlashDeviceChangeExtTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 11)
)
ciscoFlashDeviceChangeExtTrap.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceMinPartitionSizeExtended"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceNameExtended"))
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceChangeExtTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashDeviceChangeExtTrap.setDescription("A ciscoFlashDeviceChangeExtTrap is sent whenever a removable Flash device is inserted or removed.")

ciscoFlashDeviceInsertedExtNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 12)
)
ciscoFlashDeviceInsertedExtNotif.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceMinPartitionSizeExtended"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceNameExtended"))
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceInsertedExtNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashDeviceInsertedExtNotif.setDescription("A ciscoFlashDeviceInsertedExtNotif notification is sent whenever a removable Flash device is inserted.")

ciscoFlashDeviceRemovedExtNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 1, 3, 0, 13)
)
ciscoFlashDeviceRemovedExtNotif.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceMinPartitionSizeExtended"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceNameExtended"))
)
if mibBuilder.loadTexts:
    ciscoFlashDeviceRemovedExtNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashDeviceRemovedExtNotif.setDescription("A ciscoFlashDeviceRemovedExtNotif notification is sent whenever a removable Flash device removed.")


# Notifications groups

ciscoFlashNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 9)
)
ciscoFlashNotifGroup.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashCopyCompletionTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningCompletionTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpCompletionTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceChangeTrap"))
)
if mibBuilder.loadTexts:
    ciscoFlashNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashNotifGroup.setDescription("The set of notification defined by this MIB.")

ciscoFlashNotifGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 11)
)
ciscoFlashNotifGroupRev1.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashCopyCompletionTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningCompletionTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpCompletionTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInsertedNotif"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceRemovedNotif"))
)
if mibBuilder.loadTexts:
    ciscoFlashNotifGroupRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashNotifGroupRev1.setDescription("The set of notification defined by this MIB.")

ciscoFlashNotifGroupRev2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 17)
)
ciscoFlashNotifGroupRev2.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashCopyCompletionTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningCompletionTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpCompletionTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInsertedNotifRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceRemovedNotifRev1"))
)
if mibBuilder.loadTexts:
    ciscoFlashNotifGroupRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashNotifGroupRev2.setDescription("The set of notification defined by this MIB. ciscoFlashNotifGroupRev2 object is superseded by ciscoFlashNotifGroupRev3.")

ciscoFlashNotifGroupRev3 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 2, 25)
)
ciscoFlashNotifGroupRev3.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashCopyCompletionTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningCompletionTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpCompletionTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInsertedNotifRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceRemovedNotifRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionLowSpaceNotif"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionLowSpaceRecoveryNotif"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceChangeExtTrap"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInsertedExtNotif"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceRemovedExtNotif"))
)
if mibBuilder.loadTexts:
    ciscoFlashNotifGroupRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashNotifGroupRev3.setDescription("The set of notification defined by this MIB.")


# Agent capabilities


# Module compliance

ciscoFlashMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1, 1)
)
ciscoFlashMIBCompliance.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceOptionalInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpGroup"))
)
if mibBuilder.loadTexts:
    ciscoFlashMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashMIBCompliance.setDescription("The compliance statement for entities that support the Cisco Flash MIB.")

ciscoFlashMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1, 2)
)
ciscoFlashMIBComplianceRev1.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceOptionalInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpGroup"))
)
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev1.setDescription("The compliance statement for entities that support the Cisco Flash MIB. This compliance is deprecated by ciscoFlashMIBComplianceRev2.")

ciscoFlashMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1, 3)
)
ciscoFlashMIBComplianceRev2.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceOptionalInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev2.setDescription("The compliance statement for entities that support the Cisco Flash MIB. This compliance is deprecated by ciscoFlashMIBComplianceRev3.")

ciscoFlashMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1, 4)
)
ciscoFlashMIBComplianceRev3.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceOptionalInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashNotifGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev3.setDescription("The compliance statement for entities that support the Cisco Flash MIB. This compliance is deprecated by ciscoFlashMIBComplianceRev4.")

ciscoFlashMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1, 5)
)
ciscoFlashMIBComplianceRev4.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceOptionalInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashNotifGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev4.setDescription("The compliance statement for entities that support the Cisco Flash MIB. This compliance is deprecated by ciscoFlashMIBComplianceRev5.")

ciscoFlashMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1, 6)
)
ciscoFlashMIBComplianceRev5.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceOptionalInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashNotifGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev5.setDescription("The compliance statement for entities that support the Cisco Flash MIB. This compliance is deprecated by ciscoFlashMIBComplianceRev6.")

ciscoFlashMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1, 7)
)
ciscoFlashMIBComplianceRev6.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceOptionalInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashNotifGroupRev2"))
)
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev6.setDescription("The compliance statement for entities that support the Cisco Flash MIB. This compliance is deprecated by ciscoFlashMIBComplianceRev7.")

ciscoFlashMIBComplianceRev7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1, 8)
)
ciscoFlashMIBComplianceRev7.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupSupp1"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev3"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceOptionalInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashNotifGroupRev2"))
)
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev7.setDescription("The compliance statement for entities that support the Cisco Flash MIB. This compliance is deprecated by ciscoFlashMIBComplianceRev8.")

ciscoFlashMIBComplianceRev8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1, 9)
)
ciscoFlashMIBComplianceRev8.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupSupp1"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev3"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceOptionalInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashNotifGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileTypeInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev8.setDescription("The compliance statement for entities that support the Cisco Flash MIB. This compliance is deprecated by ciscoFlashMIBComplianceRev9.")

ciscoFlashMIBComplianceRev9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1, 10)
)
ciscoFlashMIBComplianceRev9.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupSupp1"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev3"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceOptionalInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashNotifGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileTypeInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoExtGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoExtGroup"))
)
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev9.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev9.setDescription("The compliance statement for entities that support the Cisco Flash MIB. This compliance is deprecated by ciscoFlashMIBComplianceRev10.")

ciscoFlashMIBComplianceRev10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1, 11)
)
ciscoFlashMIBComplianceRev10.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupSupp1"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev3"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceOptionalInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashNotifGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileTypeInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoExtGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoExtGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoExtGroupSupRev1"))
)
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev10.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev10.setDescription("The compliance statement for entities that supports the Cisco Flash MIB. This compliance is deprecated by ciscoFlashMIBComplianceRev11.")

ciscoFlashMIBComplianceRev11 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 10, 2, 1, 12)
)
ciscoFlashMIBComplianceRev11.setObjects(
      *(("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileInfoGroupSupp1"),
        ("CISCO-FLASH-MIB", "ciscoFlashChipInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashCopyOpGroupRev3"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceOptionalInfoGroupRev1"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitioningOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashMiscOpGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashNotifGroupRev3"),
        ("CISCO-FLASH-MIB", "ciscoFlashFileTypeInfoGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoGroupRev2"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoExtGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashPartitionInfoExtGroup"),
        ("CISCO-FLASH-MIB", "ciscoFlashDeviceInfoExtGroupSupRev1"))
)
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev11.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashMIBComplianceRev11.setDescription("The compliance statement for entities that supports the Cisco Flash MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FLASH-MIB",
    **{"ChecksumString": ChecksumString,
       "FlashFileType": FlashFileType,
       "ciscoFlashMIB": ciscoFlashMIB,
       "ciscoFlashMIBObjects": ciscoFlashMIBObjects,
       "ciscoFlashDevice": ciscoFlashDevice,
       "ciscoFlashDevicesSupported": ciscoFlashDevicesSupported,
       "ciscoFlashDeviceTable": ciscoFlashDeviceTable,
       "ciscoFlashDeviceEntry": ciscoFlashDeviceEntry,
       "ciscoFlashDeviceIndex": ciscoFlashDeviceIndex,
       "ciscoFlashDeviceSize": ciscoFlashDeviceSize,
       "ciscoFlashDeviceMinPartitionSize": ciscoFlashDeviceMinPartitionSize,
       "ciscoFlashDeviceMaxPartitions": ciscoFlashDeviceMaxPartitions,
       "ciscoFlashDevicePartitions": ciscoFlashDevicePartitions,
       "ciscoFlashDeviceChipCount": ciscoFlashDeviceChipCount,
       "ciscoFlashDeviceName": ciscoFlashDeviceName,
       "ciscoFlashDeviceDescr": ciscoFlashDeviceDescr,
       "ciscoFlashDeviceController": ciscoFlashDeviceController,
       "ciscoFlashDeviceCard": ciscoFlashDeviceCard,
       "ciscoFlashDeviceProgrammingJumper": ciscoFlashDeviceProgrammingJumper,
       "ciscoFlashDeviceInitTime": ciscoFlashDeviceInitTime,
       "ciscoFlashDeviceRemovable": ciscoFlashDeviceRemovable,
       "ciscoFlashPhyEntIndex": ciscoFlashPhyEntIndex,
       "ciscoFlashDeviceNameExtended": ciscoFlashDeviceNameExtended,
       "ciscoFlashDeviceSizeExtended": ciscoFlashDeviceSizeExtended,
       "ciscoFlashDeviceMinPartitionSizeExtended": ciscoFlashDeviceMinPartitionSizeExtended,
       "ciscoFlashChips": ciscoFlashChips,
       "ciscoFlashChipTable": ciscoFlashChipTable,
       "ciscoFlashChipEntry": ciscoFlashChipEntry,
       "ciscoFlashChipIndex": ciscoFlashChipIndex,
       "ciscoFlashChipCode": ciscoFlashChipCode,
       "ciscoFlashChipDescr": ciscoFlashChipDescr,
       "ciscoFlashChipWriteRetries": ciscoFlashChipWriteRetries,
       "ciscoFlashChipEraseRetries": ciscoFlashChipEraseRetries,
       "ciscoFlashChipMaxWriteRetries": ciscoFlashChipMaxWriteRetries,
       "ciscoFlashChipMaxEraseRetries": ciscoFlashChipMaxEraseRetries,
       "ciscoFlashPartitions": ciscoFlashPartitions,
       "ciscoFlashPartitionTable": ciscoFlashPartitionTable,
       "ciscoFlashPartitionEntry": ciscoFlashPartitionEntry,
       "ciscoFlashPartitionIndex": ciscoFlashPartitionIndex,
       "ciscoFlashPartitionStartChip": ciscoFlashPartitionStartChip,
       "ciscoFlashPartitionEndChip": ciscoFlashPartitionEndChip,
       "ciscoFlashPartitionSize": ciscoFlashPartitionSize,
       "ciscoFlashPartitionFreeSpace": ciscoFlashPartitionFreeSpace,
       "ciscoFlashPartitionFileCount": ciscoFlashPartitionFileCount,
       "ciscoFlashPartitionChecksumAlgorithm": ciscoFlashPartitionChecksumAlgorithm,
       "ciscoFlashPartitionStatus": ciscoFlashPartitionStatus,
       "ciscoFlashPartitionUpgradeMethod": ciscoFlashPartitionUpgradeMethod,
       "ciscoFlashPartitionName": ciscoFlashPartitionName,
       "ciscoFlashPartitionNeedErasure": ciscoFlashPartitionNeedErasure,
       "ciscoFlashPartitionFileNameLength": ciscoFlashPartitionFileNameLength,
       "ciscoFlashPartitionSizeExtended": ciscoFlashPartitionSizeExtended,
       "ciscoFlashPartitionFreeSpaceExtended": ciscoFlashPartitionFreeSpaceExtended,
       "ciscoFlashPartitionLowSpaceNotifThreshold": ciscoFlashPartitionLowSpaceNotifThreshold,
       "ciscoFlashFiles": ciscoFlashFiles,
       "ciscoFlashFileTable": ciscoFlashFileTable,
       "ciscoFlashFileEntry": ciscoFlashFileEntry,
       "ciscoFlashFileIndex": ciscoFlashFileIndex,
       "ciscoFlashFileSize": ciscoFlashFileSize,
       "ciscoFlashFileChecksum": ciscoFlashFileChecksum,
       "ciscoFlashFileStatus": ciscoFlashFileStatus,
       "ciscoFlashFileName": ciscoFlashFileName,
       "ciscoFlashFileType": ciscoFlashFileType,
       "ciscoFlashFileDate": ciscoFlashFileDate,
       "ciscoFlashFileByTypeTable": ciscoFlashFileByTypeTable,
       "ciscoFlashFileByTypeEntry": ciscoFlashFileByTypeEntry,
       "ciscoFlashFileByTypeSize": ciscoFlashFileByTypeSize,
       "ciscoFlashFileByTypeChecksum": ciscoFlashFileByTypeChecksum,
       "ciscoFlashFileByTypeStatus": ciscoFlashFileByTypeStatus,
       "ciscoFlashFileByTypeName": ciscoFlashFileByTypeName,
       "ciscoFlashFileByTypeDate": ciscoFlashFileByTypeDate,
       "ciscoFlashOps": ciscoFlashOps,
       "ciscoFlashCopyTable": ciscoFlashCopyTable,
       "ciscoFlashCopyEntry": ciscoFlashCopyEntry,
       "ciscoFlashCopySerialNumber": ciscoFlashCopySerialNumber,
       "ciscoFlashCopyCommand": ciscoFlashCopyCommand,
       "ciscoFlashCopyProtocol": ciscoFlashCopyProtocol,
       "ciscoFlashCopyServerAddress": ciscoFlashCopyServerAddress,
       "ciscoFlashCopySourceName": ciscoFlashCopySourceName,
       "ciscoFlashCopyDestinationName": ciscoFlashCopyDestinationName,
       "ciscoFlashCopyRemoteUserName": ciscoFlashCopyRemoteUserName,
       "ciscoFlashCopyStatus": ciscoFlashCopyStatus,
       "ciscoFlashCopyNotifyOnCompletion": ciscoFlashCopyNotifyOnCompletion,
       "ciscoFlashCopyTime": ciscoFlashCopyTime,
       "ciscoFlashCopyEntryStatus": ciscoFlashCopyEntryStatus,
       "ciscoFlashCopyVerify": ciscoFlashCopyVerify,
       "ciscoFlashCopyServerAddrType": ciscoFlashCopyServerAddrType,
       "ciscoFlashCopyServerAddrRev1": ciscoFlashCopyServerAddrRev1,
       "ciscoFlashCopyRemotePassword": ciscoFlashCopyRemotePassword,
       "ciscoFlashPartitioningTable": ciscoFlashPartitioningTable,
       "ciscoFlashPartitioningEntry": ciscoFlashPartitioningEntry,
       "ciscoFlashPartitioningSerialNumber": ciscoFlashPartitioningSerialNumber,
       "ciscoFlashPartitioningCommand": ciscoFlashPartitioningCommand,
       "ciscoFlashPartitioningDestinationName": ciscoFlashPartitioningDestinationName,
       "ciscoFlashPartitioningPartitionCount": ciscoFlashPartitioningPartitionCount,
       "ciscoFlashPartitioningPartitionSizes": ciscoFlashPartitioningPartitionSizes,
       "ciscoFlashPartitioningStatus": ciscoFlashPartitioningStatus,
       "ciscoFlashPartitioningNotifyOnCompletion": ciscoFlashPartitioningNotifyOnCompletion,
       "ciscoFlashPartitioningTime": ciscoFlashPartitioningTime,
       "ciscoFlashPartitioningEntryStatus": ciscoFlashPartitioningEntryStatus,
       "ciscoFlashMiscOpTable": ciscoFlashMiscOpTable,
       "ciscoFlashMiscOpEntry": ciscoFlashMiscOpEntry,
       "ciscoFlashMiscOpSerialNumber": ciscoFlashMiscOpSerialNumber,
       "ciscoFlashMiscOpCommand": ciscoFlashMiscOpCommand,
       "ciscoFlashMiscOpDestinationName": ciscoFlashMiscOpDestinationName,
       "ciscoFlashMiscOpStatus": ciscoFlashMiscOpStatus,
       "ciscoFlashMiscOpNotifyOnCompletion": ciscoFlashMiscOpNotifyOnCompletion,
       "ciscoFlashMiscOpTime": ciscoFlashMiscOpTime,
       "ciscoFlashMiscOpEntryStatus": ciscoFlashMiscOpEntryStatus,
       "ciscoFlashMIBTrapPrefix": ciscoFlashMIBTrapPrefix,
       "ciscoFlashMIBTraps": ciscoFlashMIBTraps,
       "ciscoFlashCopyCompletionTrap": ciscoFlashCopyCompletionTrap,
       "ciscoFlashPartitioningCompletionTrap": ciscoFlashPartitioningCompletionTrap,
       "ciscoFlashMiscOpCompletionTrap": ciscoFlashMiscOpCompletionTrap,
       "ciscoFlashDeviceChangeTrap": ciscoFlashDeviceChangeTrap,
       "ciscoFlashDeviceInsertedNotif": ciscoFlashDeviceInsertedNotif,
       "ciscoFlashDeviceRemovedNotif": ciscoFlashDeviceRemovedNotif,
       "ciscoFlashDeviceInsertedNotifRev1": ciscoFlashDeviceInsertedNotifRev1,
       "ciscoFlashDeviceRemovedNotifRev1": ciscoFlashDeviceRemovedNotifRev1,
       "ciscoFlashPartitionLowSpaceNotif": ciscoFlashPartitionLowSpaceNotif,
       "ciscoFlashPartitionLowSpaceRecoveryNotif": ciscoFlashPartitionLowSpaceRecoveryNotif,
       "ciscoFlashDeviceChangeExtTrap": ciscoFlashDeviceChangeExtTrap,
       "ciscoFlashDeviceInsertedExtNotif": ciscoFlashDeviceInsertedExtNotif,
       "ciscoFlashDeviceRemovedExtNotif": ciscoFlashDeviceRemovedExtNotif,
       "ciscoFlashCfg": ciscoFlashCfg,
       "ciscoFlashCfgDevInsNotifEnable": ciscoFlashCfgDevInsNotifEnable,
       "ciscoFlashCfgDevRemNotifEnable": ciscoFlashCfgDevRemNotifEnable,
       "ciscoFlashPartitionLowSpaceNotifEnable": ciscoFlashPartitionLowSpaceNotifEnable,
       "ciscoFlashMIBConformance": ciscoFlashMIBConformance,
       "ciscoFlashMIBCompliances": ciscoFlashMIBCompliances,
       "ciscoFlashMIBCompliance": ciscoFlashMIBCompliance,
       "ciscoFlashMIBComplianceRev1": ciscoFlashMIBComplianceRev1,
       "ciscoFlashMIBComplianceRev2": ciscoFlashMIBComplianceRev2,
       "ciscoFlashMIBComplianceRev3": ciscoFlashMIBComplianceRev3,
       "ciscoFlashMIBComplianceRev4": ciscoFlashMIBComplianceRev4,
       "ciscoFlashMIBComplianceRev5": ciscoFlashMIBComplianceRev5,
       "ciscoFlashMIBComplianceRev6": ciscoFlashMIBComplianceRev6,
       "ciscoFlashMIBComplianceRev7": ciscoFlashMIBComplianceRev7,
       "ciscoFlashMIBComplianceRev8": ciscoFlashMIBComplianceRev8,
       "ciscoFlashMIBComplianceRev9": ciscoFlashMIBComplianceRev9,
       "ciscoFlashMIBComplianceRev10": ciscoFlashMIBComplianceRev10,
       "ciscoFlashMIBComplianceRev11": ciscoFlashMIBComplianceRev11,
       "ciscoFlashMIBGroups": ciscoFlashMIBGroups,
       "ciscoFlashDeviceInfoGroup": ciscoFlashDeviceInfoGroup,
       "ciscoFlashDeviceOptionalInfoGroup": ciscoFlashDeviceOptionalInfoGroup,
       "ciscoFlashChipInfoGroup": ciscoFlashChipInfoGroup,
       "ciscoFlashPartitionInfoGroup": ciscoFlashPartitionInfoGroup,
       "ciscoFlashFileInfoGroup": ciscoFlashFileInfoGroup,
       "ciscoFlashCopyOpGroup": ciscoFlashCopyOpGroup,
       "ciscoFlashPartitioningOpGroup": ciscoFlashPartitioningOpGroup,
       "ciscoFlashMiscOpGroup": ciscoFlashMiscOpGroup,
       "ciscoFlashNotifGroup": ciscoFlashNotifGroup,
       "ciscoFlashFileInfoGroupRev1": ciscoFlashFileInfoGroupRev1,
       "ciscoFlashNotifGroupRev1": ciscoFlashNotifGroupRev1,
       "ciscoFlashDeviceInfoGroupRev1": ciscoFlashDeviceInfoGroupRev1,
       "ciscoFlashDeviceOptionalInfoGroupRev1": ciscoFlashDeviceOptionalInfoGroupRev1,
       "ciscoFlashCopyOpGroupRev1": ciscoFlashCopyOpGroupRev1,
       "ciscoFlashDeviceInfoGroupRev2": ciscoFlashDeviceInfoGroupRev2,
       "ciscoFlashCopyOpGroupRev2": ciscoFlashCopyOpGroupRev2,
       "ciscoFlashNotifGroupRev2": ciscoFlashNotifGroupRev2,
       "ciscoFlashCopyOpGroupRev3": ciscoFlashCopyOpGroupRev3,
       "ciscoFlashFileInfoGroupSupp1": ciscoFlashFileInfoGroupSupp1,
       "ciscoFlashFileTypeInfoGroup": ciscoFlashFileTypeInfoGroup,
       "ciscoFlashDeviceInfoExtGroup": ciscoFlashDeviceInfoExtGroup,
       "ciscoFlashPartitionInfoExtGroup": ciscoFlashPartitionInfoExtGroup,
       "ciscoFlashDeviceInfoExtGroupSupRev1": ciscoFlashDeviceInfoExtGroupSupRev1,
       "ciscoFlashPartitionInfoGroupRev1": ciscoFlashPartitionInfoGroupRev1,
       "ciscoFlashNotifGroupRev3": ciscoFlashNotifGroupRev3}
)
